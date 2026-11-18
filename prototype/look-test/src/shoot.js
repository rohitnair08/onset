const p=require('puppeteer-core');
(async()=>{
const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--hide-scrollbars']});
const pg=await b.newPage();
const F='file:///workspace/onset-prototype/look-test/index.html', D='/workspace/onset-prototype/look-test/';
const shots=[['01-start.png','#start',0],['02-feed.png','#feed',0],['03-feed-scrolled.png','#feed',+(process.argv[2]||700)],['04-feed-scrolled-2.png','#feed',+(process.argv[3]||1450)]];
for(const dpr of [1,2]){await pg.setViewport({width:390,height:844,deviceScaleFactor:dpr,isMobile:true,hasTouch:true});for(const [f0,h,y] of shots){const f=dpr==1?f0:f0.replace('.png','@2x.png');await pg.goto(F+h);await pg.evaluate(()=>document.fonts.ready);await pg.evaluate(y=>window.scrollTo(0,y),y);await new Promise(r=>setTimeout(r,300));await pg.screenshot({path:D+f});}}
await b.close();})();
