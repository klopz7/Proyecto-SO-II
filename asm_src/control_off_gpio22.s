/* * control_off_gpio22.s
 * Descripción: Enciende el GPIO 22 simulado
 * Método: Llama a la función system() de C.
 */

.global main        # Hacemos visible la función main
.extern system      # Indicamos que usaremos la función externa 'system'

.section .data
    # Comando a ejecutar.
    command: .asciz "echo 0 > /home/klopz7/proyecto_gpio/data/gpio22.txt"

.section .text
main:
    # --- Prólogo de la función (Establecer la pila) ---
    push %rbp        # Guarda el Frame Pointer antiguo
    mov %rsp, %rbp   # Establece el nuevo Frame Pointer

    # --- Preparar argumentos para system() ---
    # Cargamos la dirección del string 'command' en RDI (primer argumento)
    mov $command, %rdi

    # --- Llamar a la función ---
    call system      # Llamamos a la función system()

    # --- Preparar valor de retorno (return 0) ---
    mov $0, %rax     # Colocamos 0 en RAX (el registro de retorno)

    # --- Epílogo (Restaurar y retornar) ---
    mov %rbp, %rsp   # Restaura el puntero de la pila
    pop %rbp         # Restaura el Frame Pointer
    ret              # Retorna al sistema operativo
