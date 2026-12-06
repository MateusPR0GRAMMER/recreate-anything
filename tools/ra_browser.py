#!/usr/bin/env python3
"""Render and inspect reviewed, self-contained local HTML in Playwright."""
import argparse
import json
import shutil
import sys
from pathlib import Path

VIEWPORTS = [(1920,1080),(1366,768),(768,1024),(390,844)]
INSPECT = """() => ({
  title: document.title,
  documentWidth: document.documentElement.scrollWidth,
  documentHeight: document.documentElement.scrollHeight,
  horizontalOverflow: document.documentElement.scrollWidth > innerWidth,
  elements: Array.from(document.querySelectorAll('body *')).slice(0, 2000).map(e => {
    const r=e.getBoundingClientRect(), s=getComputedStyle(e);
    return {tag:e.tagName.toLowerCase(), x:r.x+scrollX,y:r.y+scrollY,width:r.width,height:r.height,
      display:s.display,position:s.position,color:s.color,background:s.backgroundColor,
      font:s.fontFamily,fontSize:s.fontSize,fontWeight:s.fontWeight,lineHeight:s.lineHeight,
      padding:s.padding,margin:s.margin,borderRadius:s.borderRadius,boxShadow:s.boxShadow,
      transition:s.transition,animation:s.animation};
  }).filter(e=>e.width>0 && e.height>0)
})"""


def render(source, output, *, isolated_runtime=False, trusted_js=False, axe=None, viewports=VIEWPORTS):
    from playwright.sync_api import sync_playwright
    source = source.resolve(strict=True)
    if source.suffix.lower() not in {".html", ".htm"} or source.stat().st_size > 15_000_000:
        raise ValueError("Expected reviewed single HTML <=15 MB")
    html = source.read_text(encoding="utf-8")
    if axe is not None:
        if not trusted_js or axe.stat().st_size > 8_000_000:
            raise ValueError("Axe requires reviewed local JS, --trusted-js, <=8 MB")
        axe_code = axe.read_text(encoding="utf-8")
    output.mkdir(parents=True, exist_ok=False)
    records = []
    with sync_playwright() as pw:
        launch = {"headless": True, "chromium_sandbox": not isolated_runtime, "timeout": 15000}
        system_chromium = shutil.which("chromium") or shutil.which("chromium-browser") or shutil.which("google-chrome")
        if system_chromium:
            launch["executable_path"] = system_chromium
        browser = pw.chromium.launch(**launch)
        try:
            for w,h in viewports:
                ctx = browser.new_context(viewport={"width":w,"height":h}, device_scale_factor=1, offline=True, service_workers="block", java_script_enabled=trusted_js, accept_downloads=False, reduced_motion="reduce")
                try:
                    blocked = [0]
                    def deny(route):
                        blocked[0] += 1
                        route.abort()
                    ctx.route("**/*", deny)
                    if hasattr(ctx, "route_web_socket"):
                        ctx.route_web_socket("**/*", lambda ws: ws.close())
                    page = ctx.new_page()
                    page.set_default_timeout(10000)
                    errors = []
                    page.on("pageerror", lambda error: errors.append(str(error)[:500]) if len(errors)<100 else None)
                    page.set_content(html, wait_until="load", timeout=10000)
                    info = page.evaluate(INSPECT)
                    stem = f"{w}x{h}"
                    full = info["documentHeight"] <= 10000 and info["documentWidth"] <= 4000 and info["documentHeight"]*info["documentWidth"] <= 16_000_000
                    page.screenshot(path=str(output / f"{stem}.png"), full_page=full, animations="disabled", timeout=10000)
                    info.update({"viewport":[w,h],"full_page":full,"page_errors":errors,"blocked_requests":blocked[0],"screenshot":f"{stem}.png","javascript_enabled":trusted_js,"element_limit":2000})
                    if axe is not None:
                        page.add_script_tag(content=axe_code)
                        result = page.evaluate("async () => await axe.run()")
                        info["axe"] = {"version":result.get("testEngine",{}).get("version"), "violations":[{"id":v["id"],"impact":v.get("impact"),"nodes":len(v.get("nodes",[]))} for v in result.get("violations",[])],"incomplete":len(result.get("incomplete",[]))}
                    (output / f"{stem}.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
                    records.append({"viewport":[w,h],"full_page":full,"horizontal_overflow":info["horizontalOverflow"],"page_errors":len(errors),"blocked_requests":blocked[0],"axe_executed":axe is not None})
                finally:
                    ctx.close()
        finally:
            browser.close()
    report = {"engine":"Playwright Chromium", "browser_version":browser.version,"results":records,"note":"Local self-contained HTML only; requests blocked and offline context requested. Not an OS sandbox or proof of zero network access. No interactive states tested automatically."}
    (output / "browser.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path); p.add_argument("--output", type=Path, required=True)
    p.add_argument("--isolated-runtime", action="store_true", help="Only in an already isolated disposable environment; disables Chromium sandbox")
    p.add_argument("--trusted-js", action="store_true", help="Enable JS only after review and in an isolated environment")
    p.add_argument("--axe", type=Path, help="Reviewed official compiled axe-core script; requires --trusted-js")
    a = p.parse_args()
    try:
        print(json.dumps(render(a.source,a.output,isolated_runtime=a.isolated_runtime,trusted_js=a.trusted_js,axe=a.axe),indent=2))
        return 0
    except Exception as exc:
        print(f"RA Browser: {exc}",file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
