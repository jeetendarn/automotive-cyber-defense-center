let ecuRiskChart;
let riskTrendChart;

function createCharts(){

    ecuRiskChart =
    new Chart(
        document.getElementById(
            "ecuRiskChart"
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

    riskTrendChart =
    new Chart(
        document.getElementById(
            "riskTrendChart"
        ),
        {
            type:"line",

            data:{
                labels:[
                    "T1","T2","T3","T4","T5"
                ],

                datasets:[{
                    label:"Risk Score",
                    data:[0,0,0,0,0]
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

loadRisk();

setInterval(loadRisk,3000);

async function loadRisk(){

    const riskRes =
    await fetch("/risk-score");

    const risk =
    await riskRes.json();

    const ecuRes =
    await fetch("/analytics/ecu-risk");

    const ecu =
    await ecuRes.json();

    document.getElementById(
        "riskLevel"
    ).innerText =
    risk.risk_level;

    document.getElementById(
        "totalThreats"
    ).innerText =
    risk.total_threats;

    let score = risk.total_threats * 10;

    if(score > 100)
        score = 100;

    document.getElementById(
        "riskScore"
    ).innerText =
    score;

    let engine =
    ecu["Engine ECU"] || 0;

    let brake =
    ecu["Brake ECU"] || 0;

    let info =
    ecu["Infotainment ECU"] || 0;

    let gateway =
    ecu["Gateway ECU"] || 0;

    ecuRiskChart.data.datasets[0].data = [
        engine,
        brake,
        info,
        gateway
    ];

    ecuRiskChart.update();

    const maxRisk =
    Math.max(
        engine,
        brake,
        info,
        gateway
    );

    let riskyECU =
    "Engine ECU";

    if(maxRisk===brake)
        riskyECU="Brake ECU";

    if(maxRisk===info)
        riskyECU="Infotainment ECU";

    if(maxRisk===gateway)
        riskyECU="Gateway ECU";

    document.getElementById(
        "highRiskEcu"
    ).innerText =
    riskyECU;

    riskTrendChart.data.datasets[0].data = [
        score-20,
        score-15,
        score-10,
        score-5,
        score
    ];

    riskTrendChart.update();

    document.getElementById(
        "riskSummary"
    ).innerHTML =
    `
    <div class="timeline-event">
        Current Risk Level:
        <b>${risk.risk_level}</b>
    </div>

    <div class="timeline-event">
        Most Targeted ECU:
        <b>${riskyECU}</b>
    </div>

    <div class="timeline-event">
        Total Threat Volume:
        <b>${risk.total_threats}</b>
    </div>
    `;
}