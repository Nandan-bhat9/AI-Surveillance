async function loadStatistics(){

    const response = await fetch("/api/statistics");

    const stats = await response.json();

    document.getElementById("totalEvents").innerText =
        stats.total_events;

}

async function loadEvents(){

    const response =
        await fetch("/api/events");

    const data =
        await response.json();

    const table =
        document.getElementById("eventsTable");

    table.innerHTML="";

    data.forEach(event=>{

        table.innerHTML+=`

        <tr>

            <td>${event.id}</td>

            <td>${event.timestamp}</td>

            <td>${event.class_name}</td>

            <td>${(event.confidence*100).toFixed(1)}%</td>

        </tr>

        `;

    });

}

loadStatistics();

loadEvents();

setInterval(loadStatistics,3000);

setInterval(loadEvents,3000);