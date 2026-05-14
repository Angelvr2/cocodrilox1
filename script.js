function saludar() {
    
    // let es una palabra reservada para declarar variables que cambiaran
    // const es una palabra reservada para valores constantes
    // var declarar variable pero en versiones nuevas de JS ya no se recomienda

    const humano = document.getElementById("texto_nombre").value;
    alert("Hello world, " + humano);

    // Comentario de una linea

    /*
        Comentario de
        varias lineas
    */
}

function comparar() {
    
    let a = document.getElementById("numero1").value1;
    let b = document.getElementById("numero2").value2;

    if(a > b)
        print("El numero mayor es " + a);
    else if (b > a)
        print("El numero mayor es " + b);
    else
        print("Los dos numeros son iguales");
}