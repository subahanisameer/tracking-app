const usersContainer =
    document.getElementById("users");

async function loadUsers() {

    const response =
        await fetch("/api/users");

    const users =
        await response.json();

    usersContainer.innerHTML = "";

    users.forEach(user => {

        usersContainer.innerHTML += `
            <div class="card">
                <div>
                    <h3>${user.name}</h3>
                    <p>${user.role}</p>
                </div>

                <div>
                    <input
                        type="checkbox"
                        ${user.available ? "checked" : ""}
                        onchange="toggleAvailability(
                            ${user.id},
                            this.checked
                        )"
                    >

                    <span class="${
                        user.available
                            ? "available"
                            : "busy"
                    }">
                        ${
                            user.available
                                ? "AVAILABLE"
                                : "BUSY"
                        }
                    </span>
                </div>
            </div>
        `;
    });
}


async function toggleAvailability(
    userId,
    available
) {

    await fetch(
        `/api/users/${userId}/availability`,
        {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                available: available ? 1 : 0
            })
        }
    );

    loadUsers();
}

loadUsers();
