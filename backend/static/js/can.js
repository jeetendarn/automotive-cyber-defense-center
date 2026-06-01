let messageChart;
let ecuChart;

function createCharts(){

    messageChart =
    new Chart(
        document.getElementById(
            "messageChart"
        ),
        {
            type:"bar",

            data:{
                labels:[
                    "Speed",
                    "Brake",
                    "Volume",
                    "Network"
                ],

                datasets:[{
                    label:"Messages",
                    data:[0,0,0,0]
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
                    "Engine",
                    "Brake",
                    "Infotainment",
                    "Gateway"
                ],

                datasets:[{
                    label:"Activity",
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

loadCAN();

setInterval(loadCAN,3000);

async function loadCAN(){

    const res =
    await fetch("/live/can");

    const data =
    await res.json();

    let table = "";

    let speed = 0;
    let brake = 0;
    let volume = 0;
    let network = 0;

    let engine = 0;
    let brakeEcu = 0;
    let info = 0;
    let gateway = 0;

    data.forEach(row=>{

        table += `
        <tr>
            <td>${row.id}</td>
            <td>${row.source_ecu}</td>
            <td>${row.can_id}</td>
            <td>${row.message_type}</td>
            <td>${row.value}</td>
        </tr>
        `;

        if(row.message_type==="speed")
            speed++;

        if(row.message_type==="brake_pressure")
            brake++;

        if(row.message_type==="volume")
            volume++;

        if(row.message_type==="network_status")
            network++;

        if(row.source_ecu==="Engine ECU")
            engine++;

        if(row.source_ecu==="Brake ECU")
            brakeEcu++;

        if(row.source_ecu==="Infotainment ECU")
            info++;

        if(row.source_ecu==="Gateway ECU")
            gateway++;
    });

    document.getElementById(
        "canTable"
    ).innerHTML = table;

    document.getElementById(
        "msgCount"
    ).innerText = data.length;

    document.getElementById(
        "engineCount"
    ).innerText = engine;

    document.getElementById(
        "brakeCount"
    ).innerText = brakeEcu;

    messageChart.data.datasets[0].data = [
        speed,
        brake,
        volume,
        network
    ];

    messageChart.update();

    ecuChart.data.datasets[0].data = [
        engine,
        brakeEcu,
        info,
        gateway
    ];

    ecuChart.update();
}