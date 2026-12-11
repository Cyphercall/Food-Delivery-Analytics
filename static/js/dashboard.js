const chartInstances = {};
const palette = ['#7669e8','#43bd96','#f1a66d','#69a9df','#e27e9e','#a58bd8','#d8b45e','#6bb9c7'];
Chart.defaults.font.family = "'DM Sans', sans-serif";
Chart.defaults.color = '#9295a6';
Chart.defaults.plugins.legend.labels.usePointStyle = true;
Chart.defaults.plugins.legend.labels.boxWidth = 7;

function money(n){return '₹'+Number(n||0).toLocaleString('en-IN',{maximumFractionDigits:0});}
function drawChart(id, type, labels, values, opts={}) {
  if(chartInstances[id]) chartInstances[id].destroy();
  const ctx=document.getElementById(id);
  const isPie=['doughnut','pie'].includes(type);
  chartInstances[id]=new Chart(ctx,{type,data:{labels,datasets:[{data:values,
    backgroundColor:isPie?palette:palette[0],borderColor:isPie?'#fff':palette[0],
    borderWidth:isPie?3:0,borderRadius:type==='bar'?5:0,tension:.35,fill:type==='line',
    pointRadius:type==='line'?3:0,pointBackgroundColor:palette[0]}]},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:isPie,position:'bottom',labels:{padding:15,font:{size:10}}}},
    scales:isPie?{}:{x:{grid:{display:false},ticks:{font:{size:9},maxRotation:0}},y:{beginAtZero:true,grid:{color:'#f0f0f5'},ticks:{font:{size:9},callback:v=>opts.currency?money(v):v}}}}
  });
}
async function refresh(){
  const params=new URLSearchParams();
  ['city','cuisine','status','start','end'].forEach(id=>{const v=document.getElementById(id).value;if(v && v!=='All')params.set(id,v);});
  const response=await fetch('/api/dashboard?'+params.toString());
  const data=await response.json(); const k=data.kpis,c=data.charts;
  document.getElementById('orders').textContent=k.orders.toLocaleString('en-IN');
  document.getElementById('revenue').textContent=money(k.revenue);
  document.getElementById('customers').textContent=k.customers.toLocaleString('en-IN');
  document.getElementById('aov').textContent=money(k.avg_order_value);
  document.getElementById('delivery').textContent=k.delivery_time+' min';
  document.getElementById('rating').textContent=k.rating.toFixed(2)+' / 5';
  document.getElementById('completion').textContent=k.completion_rate+'%';
  document.getElementById('completionBar').style.width=k.completion_rate+'%';
  drawChart('revenueChart','line',c.monthly_labels,c.monthly_revenue,{currency:true});
  drawChart('cuisineChart','doughnut',c.cuisine_labels,c.cuisine_values);
  drawChart('cityChart','bar',c.city_labels,c.city_values,{currency:true});
  drawChart('statusChart','doughnut',c.status_labels,c.status_values);
  drawChart('paymentChart','doughnut',c.payment_labels,c.payment_values);
  const tbody=document.getElementById('orderRows');tbody.innerHTML='';
  data.table.forEach(r=>{const tr=document.createElement('tr');tr.innerHTML=`
    <td>${r.order_id}</td><td>${r.order_date}</td><td>${r.city}</td><td>${r.restaurant}</td>
    <td><span class="status ${r.order_status}">${r.order_status}</span></td>
    <td>${money(r.order_value)}</td><td>${r.delivery_minutes} min</td><td>★ ${r.rating}</td>`;
    tbody.appendChild(tr);});
  if(!data.table.length)tbody.innerHTML='<tr><td colspan="8">No orders match the selected filters.</td></tr>';
}
['city','cuisine','status','start','end'].forEach(id=>document.getElementById(id).addEventListener('change',refresh));
document.getElementById('resetBtn').addEventListener('click',()=>{['city','cuisine','status'].forEach(id=>document.getElementById(id).value='All');document.getElementById('start').value='2025-01-01';document.getElementById('end').value='2025-12-31';refresh();});
refresh().catch(err=>console.error('Dashboard could not load:',err));
