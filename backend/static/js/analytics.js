let trendChart;
let riskChart;

function createCharts(){

    trendChart =
    new Chart(
        document.getElementById(
            "trendChart"
        ),
        {
            type:"line",

            data:{
                labels:[
                    "T1","T2","T3","T4","T5"
                ],

                datasets:[{
                    label:"Threat Trends",
                    data:[0,0,0,0,0]
                }]
            },

            options:{
                responsive:true,
                maintainAspectRatio:false
            }
        }
    );

    riskChart =
    new Chart(
        document.getElementById(
            "riskChart"
        ),
        {
            type:"bar",

            data:{
                labels:[
                    "Engine",
                    "Brake",
                    "Infotainment",
                    "Gateway"
                ],

                datasets:[{
                    label:"Risk",
                    data:[0,0,0,0]
                }]
            },

            options:{
                responsive:true,
                maintainAspectRatio:false
            }
        }
    );
}

createCharts();

loadAnalytics();

setInterval(loadAnalytics,3000);

async function loadAnalytics(){

    const socRes =
    await fetch("/soc-metrics");

    const soc =
    await socRes.json();

    const mitreRes =
    await fetch("/analytics/mitre");

    const mitre =
    await mitreRes.json();

    const riskRes =
    await fetch("/analytics/ecu-risk");

    const risk =
    await riskRes.json();

    document.getElementById(
        "openIncidents"
    ).innerText =
    soc.open_incidents;

    document.getElementById(
        "closedIncidents"
    ).innerText =
    soc.closed_incidents;

    document.getElementById(
        "totalAlerts"
    ).innerText =
    soc.total_alerts;

    document.getElementById(
        "totalThreats"
    ).innerText =
    soc.total_threats;

    let mitreHtml = "";

    Object.entries(mitre)
    .forEach(([key,val])=>{

        mitreHtml += `
        <div class="timeline-event">
            <b>${key}</b>
            <span style="float:right">
                ${val}
            </span>
        </div>
        `;
    });

    document.getElementById(
        "mitreBox"
    ).innerHTML =
    mitreHtml;

    let threats =
    soc.total_threats;

    trendChart.data.datasets[0].data = [
        threats-10,
        threats-8,
        threats-6,
        threats-3,
        threats
    ];

    trendChart.update();

    riskChart.data.datasets[0].data = [

        risk["Engine ECU"] || 0,
        risk["Brake ECU"] || 0,
        risk["Infotainment ECU"] || 0,
        risk["Gateway ECU"] || 0

    ];

    riskChart.update();

    document.getElementById(
        "executiveSummary"
    ).innerHTML =
    `
    <div class="timeline-event">
        Total Threats:
        <b>${soc.total_threats}</b>
    </div>

    <div class="timeline-event">
        Total Alerts:
        <b>${soc.total_alerts}</b>
    </div>

    <div class="timeline-event">
        Open Incidents:
        <b>${soc.open_incidents}</b>
    </div>

    <div class="timeline-event">
        Closed Incidents:
        <b>${soc.closed_incidents}</b>
    </div>
    `;
}