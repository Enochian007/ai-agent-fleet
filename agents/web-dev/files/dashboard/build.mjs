#!/usr/bin/env node
// Builds dashboard/index.html as one self contained file from src/. No arguments.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const src = path.join(here, "src");
const read = (p) => fs.readFileSync(path.join(src, p), "utf8");
const pages = fs.readdirSync(path.join(src, "pages")).filter((f) => f.endsWith(".html")).sort();
let tabs = "", body = "";
for (const f of pages) {
  const html = read(path.join("pages", f));
  const m = html.match(/<!--title:(.*?)-->/);
  const id = f.replace(/\.html$/, "").replace(/^\d+-/, "");
  const title = m ? m[1] : id;
  tabs += `<button data-tab="${id}">${title}</button>`;
  body += `<section id="${id}">${html.replace(/<!--title:.*?-->\n?/, "")}</section>\n`;
}
const out = read("index.html")
  .replace("/*CSS*/", () => read("app.css"))
  .replace("/*JS*/", () => read("app.js"))
  .replace("<!--TABS-->", () => tabs)
  .replace("<!--PAGES-->", () => body);
const tmp = path.join(here, "index.tmp.html");
fs.writeFileSync(tmp, out, "utf8");
fs.renameSync(tmp, path.join(here, "index.html"));
console.log("built dashboard/index.html with " + pages.length + " tabs");
