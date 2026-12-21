import * as si from 'simple-icons';
const want = ['siPython','siTypescript','siReact','siMaplibre','siVite','siFastapi','siJavascript','siC','siOpenjdk','siPostgresql','siHtml5','siCss','siCss3','siGit','siGithub','siSqlite','siGmail','siPytest','siLinux','siCloudflareworkers','siGithubactions','siThreedotjs','siWebgl'];
const out = {};
for (const k of want) if (si[k]) out[k] = {path: si[k].path, hex: si[k].hex, title: si[k].title};
console.log(JSON.stringify(out));
