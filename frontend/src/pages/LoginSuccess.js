import React, { useEffect } from "react";
import { useNavigate } from "react-router-dom";

function LoginSuccess() {
    const navigate = useNavigate();

    useEffect(() => {
        const params = new URLSearchParams(window.location.search);
        const access = params.get("access");
        const refresh = params.get("refresh");

        if (access) {
            localStorage.setItem("access", access);
            console.log("Token ricevuto:", access);
            if (refresh) localStorage.setItem("refresh", refresh);
            console.log("Refresh token salvato:", refresh);
            navigate("/dashboard");
        } else {
            console.error("Nessun token trovato!");
        }
    }, [navigate]);

    return <h2>Login completato! Reindirizzamento...</h2>;
}

export default LoginSuccess;
