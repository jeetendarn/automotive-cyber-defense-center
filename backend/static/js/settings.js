const slider =
document.getElementById(
    "riskThreshold"
);

const value =
document.getElementById(
    "riskValue"
);

slider.oninput = function(){

    value.innerText =
    this.value;
};

function saveSettings(){

    const settings = {

        alerts:
        document.getElementById(
            "alertsEnabled"
        ).checked,

        popup:
        document.getElementById(
            "popupEnabled"
        ).checked,

        websocket:
        document.getElementById(
            "wsEnabled"
        ).checked,

        threshold:
        slider.value
    };

    localStorage.setItem(
        "socSettings",
        JSON.stringify(settings)
    );

    alert(
        "Settings Saved Successfully"
    );
}

window.onload = function(){

    const saved =
    localStorage.getItem(
        "socSettings"
    );

    if(saved){

        const data =
        JSON.parse(saved);

        document.getElementById(
            "alertsEnabled"
        ).checked =
        data.alerts;

        document.getElementById(
            "popupEnabled"
        ).checked =
        data.popup;

        document.getElementById(
            "wsEnabled"
        ).checked =
        data.websocket;

        slider.value =
        data.threshold;

        value.innerText =
        data.threshold;
    }
}