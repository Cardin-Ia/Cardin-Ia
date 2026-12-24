import * as si from 'simple-icons';
const want = ['siPython','siTypescript','siReact','siMaplibre','siVite','siFastapi','siJavascript','siC','siOpenjdk','siPostgresql','siHtml5','siCss','siCss3','siGit','siGithub','siSqlite','siGmail','siPytest','siLinux','siCloudflareworkers','siGithubactions','siThreedotjs','siWebgl'];
const out = {};
for (const k of want) if (si[k]) out[k] = {path: si[k].path, hex: si[k].hex, title: si[k].title};
// Browser APIs have no brand mark, so these are drawn here on the same 24 x 24 grid.
Object.assign(out, {
  apiCanvas: {path: 'M3 3h18a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Zm0 2v11l5-6 4 5 3-3 6 6V5Zm13 2a2 2 0 1 1 0 4 2 2 0 0 1 0-4Z', hex: 'FF8A5C', title: 'Canvas'},
  apiWebAudio: {path: 'M1 9h2.500v6H1ZM5.900 6h2.500v12H5.900ZM10.750 2h2.500v20h-2.500ZM15.600 6h2.500v12h-2.500ZM20.500 9H23v6h-2.500Z', hex: 'FF5C8A', title: 'Web Audio API'},
  apiIndexedDB: {path: 'M12 1c5 0 9 1.700 9 4s-4 4-9 4-9-1.700-9-4 4-4 9-4ZM3 8c2 1.600 5.400 2.500 9 2.500S19 9.600 21 8v4c0 2.300-4 4-9 4s-9-1.700-9-4ZM3 15c2 1.600 5.400 2.500 9 2.500s7-.9 9-2.500v4c0 2.300-4 4-9 4s-9-1.700-9-4Z', hex: '7FD6A8', title: 'IndexedDB'},
});
console.log(JSON.stringify(out));
