import React, { useState, useEffect } from "react";
import { useNavigate, useLocation } from "react-router-dom";

function CompleteProfile() {
    const navigate = useNavigate();
    const location = useLocation();

    const [form, setForm] = useState({
        place_of_birth: "",
        date_of_birth: "",
        address: "",
        tax_code: "",
        terms_accepted: false,
    });
    const [documentPdf, setDocumentPdf] = useState(null);
    const [result, setResult] = useState("");

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;
        setForm({ ...form, [name]: type === "checkbox" ? checked : value });
    };

    const handleFileChange = (e) => {
        setDocumentPdf(e.target.files[0]);
    };

    useEffect(() => {
        const params = new URLSearchParams(location.search);
        const access = params.get("access");
        const refresh = params.get("refresh");
        if (access) localStorage.setItem("access", access);
        if (refresh) localStorage.setItem("refresh", refresh);
    }, [location.search]);

    const handleSubmit = async (e) => {
        e.preventDefault();

        const formData = new FormData();
        for (const key in form) formData.append(key, form[key]);
        if (documentPdf) formData.append("document_pdf", documentPdf);

        const access = localStorage.getItem("access");

        const res = await fetch("http://127.0.0.1:8000/api/complete-profile/", {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${access}`,
            },
            body: formData,
        });

        const text = await res.text(); // <- per debug crudo
        console.log("RAW RESPONSE:", text);
        let data;
        try { data = JSON.parse(text); } catch { data = { raw: text }; }

        if (!res.ok) {
            console.error("❌ Errore:", data);
            alert("Errore salvataggio: " + JSON.stringify(data));
            return;
        }

        console.log("✅ Profilo completato:", data);
        alert("Profilo completato!");
        navigate("/dashboard");
    };


    return (
        <div style={{ padding: "20px" }}>
            <h1>Completa il tuo profilo</h1>
            <form onSubmit={handleSubmit}>
                <input name="place_of_birth" placeholder="Luogo di nascita" onChange={handleChange} /><br />
                <input type="date" name="date_of_birth" onChange={handleChange} /><br />
                <input name="address" placeholder="Indirizzo di residenza" onChange={handleChange} /><br />
                <input name="tax_code" placeholder="Codice Fiscale" onChange={handleChange} /><br />
                <label>
                    Documento PDF: <input type="file" accept="application/pdf" onChange={handleFileChange} />
                </label><br />
                <label>
                    <input type="checkbox" name="terms_accepted" onChange={handleChange} />
                    Accetto i termini
                </label><br />
                <button type="submit">Salva</button>
            </form>
            <p>{result}</p>
        </div>
    );
}

export default CompleteProfile;
