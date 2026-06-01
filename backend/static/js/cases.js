loadCases();

async function loadCases(){

    const res =
    await fetch("/incidents");

    const data =
    await res.json();

    let table =
    document.getElementById(
        "casesTable"
    );

    table.innerHTML = "";

    data.forEach(c => {

       table.innerHTML += `

<tr onclick="loadHistory(${c.id})">

<td>${c.id}</td>

<td>${c.incident_name}</td>

<td>${c.status}</td>

<td>${c.severity}</td>

<td>${c.assigned_to}</td>

</tr>
`;
    });
}

async function addNote(){

    const incidentId =
    document.getElementById(
        "incidentId"
    ).value;

    const analyst =
    document.getElementById(
        "analyst"
    ).value;

    const note =
    document.getElementById(
        "note"
    ).value;

    await fetch(
        `/case/${incidentId}/note`,
        {
            method:"POST",

            headers:{
                "Content-Type":
                "application/json"
            },

            body:JSON.stringify({

                analyst: analyst,

                note: note

            })
        }
    );

    alert("Note Added");

    loadHistory(
        incidentId
    );
}

async function loadHistory(id){

    const res =
    await fetch(
        `/case/${id}/history`
    );

    const data =
    await res.json();

    let timeline =
    document.getElementById(
        "caseTimeline"
    );

    timeline.innerHTML = "";

    data.forEach(item => {

        timeline.innerHTML += `

        <div
        class="timeline-event">

            <b>
                ${item.analyst}
            </b>

            <br>

            ${item.note}

            <br>

            <small>
                ${item.timestamp}
            </small>

        </div>
        `;
    });
}

async function assignCase(){

    const id =
    document.getElementById(
        "assignIncident"
    ).value;

    const analyst =
    document.getElementById(
        "assignUser"
    ).value;

    await fetch(
        `/incident/${id}/assign?analyst=${analyst}`
    );

    loadCases();

    alert(
        "Analyst Assigned"
    );
}