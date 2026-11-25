
const FAVORITES_KEY = "pequecine_favoritos";

function obtenerFavoritos() {
    try {
        const datos = JSON.parse(
            localStorage.getItem(FAVORITES_KEY) || "[]"
        );

        return Array.isArray(datos) ? datos : [];
    } catch {
        return [];
    }
}

function guardarFavoritos(favoritos) {
    localStorage.setItem(
        FAVORITES_KEY,
        JSON.stringify(favoritos)
    );
}

function actualizarBotones() {
    const favoritos = obtenerFavoritos();

    document.querySelectorAll("[data-favorite]").forEach(boton => {
        const id = Number(boton.dataset.favorite);
        const activo = favoritos.includes(id);

        boton.classList.toggle("active", activo);

        if (boton.classList.contains("detail-favorite")) {
            boton.textContent = activo
                ? "♥ En mis favoritos"
                : "♡ Agregar a favoritos";
        } else {
            boton.textContent = activo ? "♥" : "♡";
        }

        boton.setAttribute(
            "aria-pressed",
            activo ? "true" : "false"
        );
    });
}

function actualizarPaginaFavoritos() {
    const tarjetas = document.querySelectorAll(
        "[data-favorite-card]"
    );

    const mensaje = document.getElementById("empty-favorites");
    const favoritos = obtenerFavoritos();

    let cantidad = 0;

    tarjetas.forEach(tarjeta => {
        const id = Number(tarjeta.dataset.favoriteCard);
        const mostrar = favoritos.includes(id);

        tarjeta.hidden = !mostrar;

        if (mostrar) cantidad++;
    });

    if (mensaje) {
        mensaje.hidden = cantidad !== 0;
    }
}

document.querySelectorAll("[data-favorite]").forEach(boton => {
    boton.addEventListener("click", () => {
        const id = Number(boton.dataset.favorite);
        let favoritos = obtenerFavoritos();

        if (favoritos.includes(id)) {
            favoritos = favoritos.filter(item => item !== id);
        } else {
            favoritos.push(id);
        }

        guardarFavoritos(favoritos);

        actualizarBotones();
        actualizarPaginaFavoritos();
    });
});

actualizarBotones();
actualizarPaginaFavoritos();
