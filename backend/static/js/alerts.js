let severityChart;

function createChart(){

    severityChart =
    new Chart(
        document.getElementById(
            "severityChart"
        ),
        {
            type:"bar",

            data:{
                labels:[
                    "HIGH",
                    "MEDIUM",
                    "LOW"
                ],

                datasets:[{
                    label:"Alerts",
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

createChart();

loadAlerts();

setInterval(loadAlerts,3000);

async function loadAlerts(){

    const res =
    await fetch("/alerts");

    const alerts =
    await res.json();

    let table = "";

    let high = 0;
    let medium = 0;
    let low = 0;

    let open = 0;
    let resolved = 0;

    alerts.forEach(a=>{

        if(a.severity==="HIGH")
            high++;

        if(a.severity==="MEDIUM")
            medium++;

        if(a.severity==="LOW")
            low++;

        if(a.status==="OPEN")
            open++;
        else
            resolved++;

        table += `
        <tr>
            <td>${a.id}</td>
            <td>${a.timestamp}</td>
            <td>${a.alert_name}</td>
            <td>${a.severity}</td>
            <td>${a.status}</td>
        </tr>
        `;
    });

    document.getElementById(
        "alertsTable"
    ).innerHTML = table;

    document.getElementById(
        "totalAlerts"
    ).innerText = alerts.length;

    document.getElementById(
        "highAlerts"
    ).innerText = high;

    document.getElementById(
        "openAlerts"
    ).innerText = open;

    document.getElementById(
        "resolvedAlerts"
    ).innerText = resolved;

    severityChart.data.datasets[0].data = [
        high,
        medium,
        low
    ];

    severityChart.update();

    document.getElementById(
        "statusOverview"
    ).innerHTML =
    `
    <div class="timeline-event">
        Open Alerts : ${open}
    </div>

    <div class="timeline-event">
        Resolved Alerts : ${resolved}
    </div>

    <div class="timeline-event">
        High Severity : ${high}
    </div>
    `;
}