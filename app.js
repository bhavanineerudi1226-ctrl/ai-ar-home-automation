const names={living_room_light:'Living room light',fan:'Fan',security_alarm:'Security alarm'};
async function api(path,body){return fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}).then(r=>r.json())}
function render(s){
 document.querySelector('#devices').innerHTML=Object.entries(s.devices).map(([k,v])=>`<div class="device"><span>${names[k]}</span><button data-device="${k}">${v?'ON':'OFF'}</button></div>`).join('');
 document.querySelectorAll('[data-device]').forEach(b=>b.onclick=async()=>{await api('/api/device',{device:b.dataset.device,on:b.textContent==='OFF'});refresh()});
 document.querySelector('#lamp').classList.toggle('active',s.devices.living_room_light);
 document.querySelector('#fan').classList.toggle('active',s.devices.fan);
 document.querySelector('#alarm').classList.toggle('active',s.devices.security_alarm);
 document.querySelector('#history').innerHTML=s.history.slice().reverse().map(x=>`<li>${x.message}</li>`).join('')||'<li>No activity yet</li>';
}
async function refresh(){render(await fetch('/api/state').then(r=>r.json()))}
async function sendSensors(){
 const temp=Number(document.querySelector('#temp').value), motion=Number(document.querySelector('#motion').value), light=Number(document.querySelector('#light').value);
 document.querySelector('#tempval').value=temp;document.querySelector('#lightval').value=light;
 await api('/api/sensor',{sensor:'temperature_c',value:temp});await api('/api/sensor',{sensor:'motion',value:motion});await api('/api/sensor',{sensor:'ambient_light',value:light});
}
['temp','motion','light'].forEach(id=>document.querySelector('#'+id).addEventListener('change',sendSensors));
document.querySelector('#run').onclick=async()=>{await sendSensors();await api('/api/automation/run',{});refresh()};
refresh();
