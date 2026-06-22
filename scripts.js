// Scroll suave

document.querySelectorAll('a[href^="#"]').forEach(link => {

    link.addEventListener('click', function(e){

        e.preventDefault();

        const destino = document.querySelector(
            this.getAttribute('href')
        );

        destino.scrollIntoView({
            behavior:'smooth'
        });

    });

});


// Mensaje de bienvenida

window.addEventListener('load', () => {

    console.log(
        "Sistema de Control de Dosificación cargado correctamente"
    );

});