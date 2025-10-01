import React, { useEffect, useState } from "react";

function Dashboard() {
    const [user, setUser] = useState(null);

    useEffect(() => {
        const access = localStorage.getItem("access");
        fetch("http://127.0.0.1:8000/api/me/", {
            headers: {
                "Authorization": `Bearer ${access}`,
            },
        })
            .then((res) => res.json())
            .then((data) => setUser(data))
            .catch(() => setUser(null));
    }, []);

    return (
        <h1>
            {user ? `Ciao ${user.first_name || ""} ${user.last_name || ""}` : "Benvenuto nella Dashboard"}
        </h1>
    );
}

export default Dashboard;
