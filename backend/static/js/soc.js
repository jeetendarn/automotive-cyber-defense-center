let threatChart;
let ecuChart;

async function loadDashboard() {

    try {

        const statsRes =
        await fetch("/analytics/dashboard");

        const stats =
        await statsRes.json();

        document.getElementById(
            "totalThreats"
        ).innerText =
        stats.total_threats;

        document.getElementById(
            "totalAlerts"
        ).innerText =
        stats.total_alerts;

        document.getElementById(
            "totalIncidents"
        ).innerText =
        stats.total_incidents;

        document.getElementById(
            "riskLevel"
        ).innerText =
        stats.risk_level;

    }

    catch(error){

        console.log(error);

    }

}

async function loadTimeline(){

    try{

        const response =
        await fetch("/timeline");

        const data =
        await response.json();

        const timeline =
        document.getElementById(
            "timelineBox"
        );

        timeline.innerHTML = "";

        data.forEach(item => {

            timeline.innerHTML += `

            <div class="timeline-event">

                <strong>
                ${item.event}
                </strong>

                <br>

                Severity:
                ${item.severity}

                <br>

                ${item.time}

            </div>

            `;
        });

    }

    catch(error){

        console.log(error);

    }

}
async function updateThreatChart(){

    const response =
    await fetch(
        "/analytics/threats"
    );

    const data =
    await response.json();

    threatChart.data.datasets[0].data = [

        data.OVERSPEED_ATTACK || 0,
        data.BRAKE_MANIPULATION_ATTACK || 0,
        data.INFOTAINMENT_ABUSE || 0

    ];

    threatChart.update();

}

async function updateECUChart(){

    const response =
    await fetch(
        "/analytics/ecu-risk"
    );

    const data =
    await response.json();

    ecuChart.data.datasets[0].data = [

        data["Engine ECU"] || 0,
        data["Brake ECU"] || 0,
        data["Infotainment ECU"] || 0

    ];

    ecuChart.update();
}

async function refreshDashboard(){

    await loadDashboard();

    await loadTimeline();

    await updateThreatChart();

    await updateECUChart();

    await loadExecutiveSummary();

}

refreshDashboard();

setInterval(async ()=>{

    await refreshDashboard();

    await checkLatestThreat();

},3000);


function createCharts(){

    threatChart =
    new Chart(
        document.getElementById(
            "threatChart"
        ),
        {
            type:"bar",

            data:{
                labels:[
                    "Overspeed",
                    "Brake",
                    "Infotainment"
                ],

                datasets:[{
                    label:"Threats",
                    data:[0,0,0]
                }]
            },

            options:{
                responsive:true,
                maintainAspectRatio:false
            }
        }
    );

    ecuChart =
    new Chart(
        document.getElementById(
            "ecuChart"
        ),
        {
            type:"bar",

            data:{
                labels:[
                    "Engine ECU",
                    "Brake ECU",
                    "Infotainment ECU"
                ],

                datasets:[{
                    label:"Risk",
                    data:[0,0,0]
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

console.log("SOC Loaded");

function highlightECU(ecuName){

    let selector = "";

    if(ecuName === "Engine ECU")
        selector = ".engine-node";

    else if(ecuName === "Brake ECU")
        selector = ".brake-node";

    else if(ecuName === "Gateway ECU")
        selector = ".gateway-node";

    else if(ecuName === "Infotainment ECU")
        selector = ".infotainment-node";

    if(selector){

        const node =
        document.querySelector(selector);

        if(node){

            node.classList.add(
                "threat-active"
            );

            setTimeout(()=>{

                node.classList.remove(
                    "threat-active"
                );

            },5000);
        }
    }
}

let lastThreatId = 0;

async function checkLatestThreat(){

    try{

        const response =
        await fetch("/live/threats");

        const threats =
        await response.json();

        if(threats.length > 0){

            const latest =
            threats[0];

            highlightECU(
                latest.source_ecu
            );

            if(
                latest.id !==
                lastThreatId
            ){

                lastThreatId =
                latest.id;

                showNotification(
                    latest
                );
            }
        }

    }

    catch(error){

        console.log(error);
    }
}
function showNotification(threat){

    const container =
    document.getElementById(
        "notificationContainer"
    );

    const notification =
    document.createElement("div");

    notification.className =
    "notification";

    const currentTime =
    new Date()
    .toLocaleTimeString();

    notification.innerHTML = `

        <div class="notification-title">

            🚨 ${threat.threat_type}

        </div>

        <div>

            ECU:
            ${threat.source_ecu}

        </div>

        <div>

            Severity:
            ${threat.severity}

        </div>

        <small>

            ${currentTime}

        </small>

    `;

    container.prepend(
        notification
    );

    setTimeout(()=>{

        notification.remove();

    },5000);
}

async function loadExecutiveSummary(){

    try{

        const response =
        await fetch(
            "/executive-report"
        );

        const data =
        await response.json();

        document.getElementById(
            "executiveSummary"
        ).innerHTML = `

        <div class="executive-grid">

            <div class="summary-card">

                <h4>
                Threats
                </h4>

                <h2>
                ${data.total_threats}
                </h2>

            </div>

            <div class="summary-card">

                <h4>
                Alerts
                </h4>

                <h2>
                ${data.total_alerts}
                </h2>

            </div>

            <div class="summary-card">

                <h4>
                Incidents
                </h4>

                <h2>
                ${data.total_incidents}
                </h2>

            </div>

            <div class="summary-card">

                <h4>
                Risk Level
                </h4>

                <h2>
                ${data.risk_level}
                </h2>

            </div>

        </div>

        <div class="executive-text">

            <strong>
            Executive Assessment
            </strong>

            <br><br>

            Automotive Cyber Defense Center is currently operating at

            <span class="risk-highlight">

            ${data.risk_level}

            </span>

            risk level.

            Total detected threats:
            ${data.total_threats}

            with
            ${data.total_incidents}

            active incident records generated.

        </div>

        `;

    }

    catch(error){

        console.log(error);

    }
}