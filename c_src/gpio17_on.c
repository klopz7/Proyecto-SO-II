#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>

// Definimos la ruta completa del archivo GPIO 17.
#define GPIO_PATH "/home/klopz7/proyecto_gpio/data/gpio17.txt"
#define STATE_TO_WRITE "1" // Estado: Encendido

int main() {
    FILE *fp;

    // 1. Apertura del archivo en modo escritura (w)
    fp = fopen(GPIO_PATH, "w");
    if (fp == NULL) {
        // Manejo de errores de apertura (permisos o ruta)
        fprintf(stderr, "Error: No se pudo abrir el archivo %s. (%s)\n", GPIO_PATH, strerror(errno));
        return 1;
    }

    // 2. Escritura del estado
    fprintf(fp, "%s", STATE_TO_WRITE);

    // 3. Cierre del archivo
    fclose(fp);
    
    // fprintf(stdout, "GPIO 17 Encendido.\n"); 
    return 0;
}
