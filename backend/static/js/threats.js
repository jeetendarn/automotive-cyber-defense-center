let mitreChart;
let threatDistribution;

function createCharts(){

    mitreChart = new Chart(
        document.getElementById("mitreChart"),
        {
            type:"bar",
            data:{
                labels:[],
                datasets:[{
                    label:"MITRE Techniques",
                    data:[]
                }]
            }
        }
    );

    threatDistribution = new Chart(
        document.getElementById("threatDistribution"),
        {
            type:"doughnut",
            data:{
                labels:[],
                datasets:[{
                    data:[]
                }]
            }
        }
    );
}

createCharts();

async function loadThreats(){

    const threats =
    await fetch("/live/threats")
    .then(r=>r.json());

    const mitre =
    await fetch("/analytics/mitre")
    .then(r=>r.json());

    const intel =
    await fetch("/threat-intel")
    .then(r=>r.json());

    let table =
    document.getElementById("threatTable");

    table.innerHTML="";

    threats.forEach(t=>{

        table.innerHTML += `
        <tr>
            <td>${t.id}</td>
            <td>${t.source_ecu}</td>
            <td>${t.threat_type}</td>
            <td>${t.severity}</td>
        </tr>
        `;
    });

    document.getElementById(
        "totalThreats"
    ).innerText =
    threats.length;

    mitreChart.data.labels =
    Object.keys(mitre);

    mitreChart.data.datasets[0].data =
    Object.values(mitre);

    mitreChart.update();

    let threatCounts = {};

    threats.forEach(t=>{

        threatCounts[t.threat_type] =
        (threatCounts[t.threat_type] || 0) + 1;
    });

    threatDistribution.data.labels =
    Object.keys(threatCounts);

    threatDistribution.data.datasets[0].data =
    Object.values(threatCounts);

    threatDistribution.update();

    let intelBox =
    document.getElementById("intelBox");

    intelBox.innerHTML="";

    intel.forEach(item=>{

        intelBox.innerHTML += `
        <div class="timeline-event">
            <b>${item.name}</b><br>
            ${item.description}
        </div>
        `;
    });
}

loadThreats();

setInterval(
    loadThreats,
    5000
);