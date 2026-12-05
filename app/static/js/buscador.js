// Oculta las tareas que no coinciden con lo que se escribe en el buscador.
const buscador = document.getElementById("buscador");
const sinResultados = document.getElementById("sin-resultados");


// Sin tareas no hay buscador: getElementById devuelve null
if (buscador !== null) {
    buscador.addEventListener("input", () => {
        
        const texto = buscador.value.trim().toLowerCase();
        let visibles = 0;
        
        for (const tarea of document.querySelectorAll("[data-task-item]")) {
            // Título de esta tarea, en minúsculas, y si contiene lo escrito
            const titulo = tarea.querySelector(".task-title").textContent.toLowerCase();
            const coincide = titulo.includes(texto);

            // Oculta la que no coincide y resalta la que sí (solo si hay algo escrito)
            tarea.classList.toggle("d-none", !coincide);
            tarea.classList.toggle("coincide", coincide && texto !== "");
            if (coincide) {
                visibles++;
            }
        }

        sinResultados.classList.toggle("d-none", visibles > 0);
    });

    // La tecla / lleva al buscador, como en GitHub o YouTube
    document.addEventListener("keydown", (evento) => {
    if (evento.key === "/" && document.activeElement !== buscador) {
        evento.preventDefault();
        buscador.focus();
    }
});
}