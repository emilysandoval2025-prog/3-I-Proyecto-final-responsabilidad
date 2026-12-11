const selector = document.getElementById('compromiso');
const boton = document.getElementById('btnCompromiso');
const resultado = document.getElementById('resultado');

boton.addEventListener('click', function() {

    const compromiso = selector.value;

    if (compromiso === '') {
        resultado.textContent = 'Por favor, selecciona un compromiso.';
        resultado.className = 'mensaje-error';
    } else {
        resultado.textContent = '¡Excelente! Tu compromiso es: ' + compromiso;
        resultado.className = 'mensaje-exito';
    }

});
