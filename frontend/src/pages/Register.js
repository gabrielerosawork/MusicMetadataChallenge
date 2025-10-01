import React, { useState } from "react";

function Register() {
    const [form, setForm] = useState({
        username: "",
        first_name: "",
        last_name: "",
        email: "",
        place_of_birth: "",
        date_of_birth: "",
        address: "",
        tax_code: "",
        terms_accepted: false,
    });
    const [documentPdf, setDocumentPdf] = useState(null);

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;
        setForm({ ...form, [name]: type === "checkbox" ? checked : value });
    };

    const handleFileChange = (e) => {
        setDocumentPdf(e.target.files[0]);
    };

    const handleRegister = async (e) => {
        e.preventDefault();
        const formData = new FormData();
        for (const key in form) {
            formData.append(key, form[key]);
        }
        if (documentPdf) {
            formData.append("document_pdf", documentPdf);
        }

        const res = await fetch("http://127.0.0.1:8000/api/register/", {
            method: "POST",
            body: formData,
        });
        const data = await res.json();
        console.log("Registrazione:", data);
    };

    // redirect per Google OAuth
    const handleGoogleRegister = () => {
        window.location.href = "http://127.0.0.1:8000/accounts/google/login/";
    };

    return (
        <div style={{ padding: "20px" }}>
            <h1>Registrazione Utente</h1>
            <form onSubmit={handleRegister}>
                <input name="username" placeholder="Username" onChange={handleChange} /><br />
                <input name="first_name" placeholder="Nome" onChange={handleChange} /><br />
                <input name="last_name" placeholder="Cognome" onChange={handleChange} /><br />
                <input type="email" name="email" placeholder="Email" onChange={handleChange} /><br />
                <input name="place_of_birth" placeholder="Luogo di nascita" onChange={handleChange} /><br />
                <input type="date" name="date_of_birth" onChange={handleChange} /><br />
                <input name="address" placeholder="Indirizzo" onChange={handleChange} /><br />
                <input name="tax_code" placeholder="Codice fiscale" onChange={handleChange} /><br />
                <label>
                    Documento PDF:
                    <input type="file" accept="application/pdf" onChange={handleFileChange} />
                </label><br />
                <label>
                    <input type="checkbox" name="terms_accepted" onChange={handleChange} />
                    Accetto i termini
                </label><br />
                <button type="submit">Registrati</button>
            </form>

            <hr />

            <button onClick={handleGoogleRegister} style={{ marginTop: "10px", background: "#4285F4", color: "white", padding: "10px" }}>
                Registrati con Google
            </button>
        </div>
    );
}

export default Register;
