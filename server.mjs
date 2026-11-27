import express from 'express';
const app=express(); app.use(express.json({limit:'16kb'}));
const base=process.env.BACKEND_URL||'http://localhost:8000';
app.use('/api',async(req,res)=>{
 if(!/^\/(health|appointments(?:\/DEMO-\d+)?|analytics|summary|seed)$/.test(req.path)) return res.sendStatus(404);
 try {const upstream=await fetch(base+req.path,{method:req.method,headers:{'Content-Type':'application/json'},body:['GET','HEAD'].includes(req.method)?undefined:JSON.stringify(req.body),signal:AbortSignal.timeout(15000)});res.status(upstream.status).type('application/json').send(await upstream.text());}catch{res.status(502).json({error:'Backend unavailable'});}
});
app.use(express.static('public')); app.listen(3000,'0.0.0.0');
