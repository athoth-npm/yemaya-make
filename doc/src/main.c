#include <stdio.h>
#include <string_ops.h>

int main(void) {
    char message[128];
    
    printf("[App] Démarrage du programme principal...\n");
    formater_resultat_math(3.0, 4.0, message, sizeof(message));
    printf("[App] Sortie obtenue: %s\n", message);
    return 0;
}

/* main.c */
