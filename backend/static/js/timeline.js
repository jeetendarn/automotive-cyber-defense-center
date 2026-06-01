async function loadTimeline(){

    const res =
    await fetch(
        "/timeline/all"
    );

    const data =
    await res.json();

    let container =
    document.getElementById(
        "timelineContainer"
    );

    container.innerHTML = "";

    data.forEach(item=>{

        let color =
        "#00d4ff";

        if(
            item.severity === "HIGH"
        )
            color="#ff4d4d";

        if(
            item.severity === "MEDIUM"
        )
            color="#ffaa00";

        if(
            item.severity === "LOW"
        )
            color="#00ff88";

        container.innerHTML += `

        <div class="timeline-card"
             style="
             border-left:5px solid ${color};
             ">

            <h5>
                ${item.type}
            </h5>

            <b>
                ${item.title}
            </b>

            <p>
                ${item.description}
            </p>

            <small>
                ${item.time}
            </small>

        </div>

        `;
    });
}

loadTimeline();

setInterval(
    loadTimeline,
    5000
);