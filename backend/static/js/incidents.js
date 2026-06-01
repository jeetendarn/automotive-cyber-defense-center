async function loadIncidents(){

    const incidents =
    await fetch("/incidents")
    .then(r=>r.json());

    let table =
    document.getElementById(
        "incidentTable"
    );

    table.innerHTML="";

    let open=0;
    let investigating=0;
    let closed=0;

    incidents.forEach(i=>{

        if(i.status==="OPEN") open++;
        if(i.status==="INVESTIGATING") investigating++;
        if(i.status==="CLOSED") closed++;

        table.innerHTML += `
        <tr>

            <td>${i.id}</td>

            <td>${i.incident_name}</td>

            <td>${i.severity}</td>

            <td>${i.status}</td>

            <td>${i.assigned_to}</td>

            <td>

                <button
                onclick="updateStatus(${i.id},'INVESTIGATING')"
                class="btn btn-warning btn-sm">

                Investigate

                </button>

                <button
                onclick="updateStatus(${i.id},'CLOSED')"
                class="btn btn-success btn-sm">

                Close

                </button>

                <button
                onclick="updateStatus(${i.id},'OPEN')"
                class="btn btn-danger btn-sm">

                Reopen

                </button>

            </td>

        </tr>
        `;
    });

    document.getElementById(
        "openCount"
    ).innerText = open;

    document.getElementById(
        "investigatingCount"
    ).innerText = investigating;

    document.getElementById(
        "closedCount"
    ).innerText = closed;

    document.getElementById(
        "totalCount"
    ).innerText =
    incidents.length;
}

async function updateStatus(id,status){

    await fetch(
        `/incident/${id}/status?status=${status}`
    );

    loadIncidents();
}

loadIncidents();

setInterval(
    loadIncidents,
    5000
);