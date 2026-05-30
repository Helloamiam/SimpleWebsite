async function addUser() {

    const username =
        document.getElementById("username").value;

    await fetch(
        "http://127.0.0.1:5000/users",
        {
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                username:username
            })
        }
    );

    loadUsers();
}

async function loadUsers() {

    const response =
        await fetch("http://127.0.0.1:5000/users");

    const data =
        await response.json();

    const list =
        document.getElementById("users");

    list.innerHTML = "";

    data.forEach(user => {

        list.innerHTML +=
            `<li>${user[0]} - ${user[1]}</li>`;

    });
}