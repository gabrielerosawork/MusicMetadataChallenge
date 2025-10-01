import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

function Login() {
    const navigate = useNavigate();
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError("");
        try {
            const res = await fetch("http://127.0.0.1:8000/api/token/", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ email, password }),
            });
            const data = await res.json();
            if (res.ok && data.access) {
                localStorage.setItem("access", data.access);
                localStorage.setItem("refresh", data.refresh);
                navigate("/dashboard");
            } else {
                setError(data.detail || "Credenziali non valide");
            }
        } catch {
            setError("Errore di rete");
        }
    };

    const handleGoogleLogin = () => {
        window.location.href = "http://127.0.0.1:8000/accounts/google/login/";
    };

    return (
        <div style={{ maxWidth: 400, margin: "40px auto", padding: 20, border: "1px solid #ccc", borderRadius: 8 }}>
            <h2>Accedi</h2>
            <form onSubmit={handleSubmit}>
                <input
                    type="email"
                    placeholder="Email"
                    value={email}
                    onChange={e => setEmail(e.target.value)}
                    required
                    style={{ width: "100%", marginBottom: 10 }}
                />
                <input
                    type="password"
                    placeholder="Password"
                    value={password}
                    onChange={e => setPassword(e.target.value)}
                    required
                    style={{ width: "100%", marginBottom: 10 }}
                />
                <button type="submit" style={{ width: "100%", marginBottom: 10 }}>Accedi</button>
            </form>
            <button onClick={handleGoogleLogin} style={{ width: "100%", background: "#4285F4", color: "white", border: "none", padding: "10px 0", borderRadius: 4 }}>
                Accedi con Google
            </button>
            {error && <p style={{ color: "red", marginTop: 10 }}>{error}</p>}
        </div>
    );
}

export default Login;
