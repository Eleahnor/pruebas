import os
import base64
from key_exchange_core import KeyExchangeSystem

class ConsoleInterface:
    def __init__(self):
        self.system = KeyExchangeSystem()
        self.current_user = "Director"
        
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        print("=" * 50)
        print("    FIRMA PEARSON ")
        print("=" * 50)
        print(f"Usuario: {self.current_user}")
        print()
    
    def main_menu(self):
        while True:
            self.clear_screen()
            self.print_header()
            print("1. Generar mis llaves")
            # print("2. Agregar llave pública de miembro")
            # print("3. Generar y distribuir llave simétrica")
            print("4. Ver mis llaves")
            # print("5. Ver miembros del equipo")
            print("6. Guardar/Cargar configuración")
            print("7. Cambiar usuario")
            print("8. Crear firma digital")
            print("9. Verificar firma digital")
            print("0. Salir")
            print()
            
            choice = input("Seleccione una opción: ").strip()
            
            if choice == "1":
                self.generate_keys()
            # elif choice == "2":
            #     self.add_member_key()
            # elif choice == "3":
            #     self.distribute_symmetric_key()
            elif choice == "4":
                self.view_my_keys()
            # elif choice == "5":
            #     self.view_team_members()
            elif choice == "6":
                self.config_menu()
            elif choice == "7":
                self.change_user()
            elif choice == "8":
                self.create_signature()
            elif choice == "9":
                self.verify_signature()
            elif choice == "0":
                print("Saliendo...")
                break
            else:
                input("Opción inválida. Presione Enter para continuar...")
    
    def generate_keys(self):
        self.clear_screen()
        self.print_header()
        print("Generando par de llaves RSA...")
        
        # Configurar user id
        self.system.user_id = self.current_user
        public_key_pem = self.system.gen_kpair()
        
        print("🗝️ Llaves generadas exitosamente")
        print(f" Llave pública: {public_key_pem[:50]}...")
        print(f" - Llave privada guardada en: private_key_{self.current_user}.pem")
        print(f" - Llave pública guardada en: public_key_{self.current_user}.pem")
        input("\nPresione Enter para continuar...")
    
    def view_my_keys(self):
        self.clear_screen()
        self.print_header()
        print("🗝️ MIS LLAVES 🗝️")
        
        if self.system.public_key:
            print("\nLlave Pública:")
            print(self.system.get_public_key_pem())
        else:
            print("No hay llaves generadas.")
        
        # Verificar si existen llaves locales
        if self.system.user_id:
            # Verificar llave privada
            private_key_file = f"private_key_{self.system.user_id}.pem"
            if os.path.exists(private_key_file):
                print(f"\n✓ Llave privada en: {private_key_file}")
            else:
                print(f"\n✗ No se encontró llave privada local para {self.system.user_id}")
            
            # Verificar llave pública
            public_key_file = f"public_key_{self.system.user_id}.pem"
            if os.path.exists(public_key_file):
                print(f"✓ Llave pública en: {public_key_file}")
            else:
                print(f"✗ No se encontró llave pública local para {self.system.user_id}")
        
        input("\nPresione Enter para continuar...")
    
    def create_signature(self):
        self.clear_screen()
        self.print_header()
        print("CREAR FIRMA DIGITAL")
        
        # Verificar que el usuario tenga llaves
        if not self.system.private_key:
            print("Debe generar sus llaves primero (Opción 1)")
            input("\nPresione Enter para continuar...")
            return
        
        message = input("Mensaje a firmar: ").strip()
        if not message:
            message = "Mensaje de prueba"
        
        try:
            signature = self.system.create_signature(message)
            print(f"\n✓ Firma creada exitosamente:")
            print(f"Mensaje: {message}")
            print(f"Firma (base64): {signature}")
            
            # Mostrar también la llave pública para facilitar la verificación
            print(f"\nLlave pública del firmante ({self.current_user}):")
            print(self.system.get_public_key_pem())
            
        except Exception as e:
            print(f"✗ Error creando firma: {e}")
        
        input("\nPresione Enter para continuar...")

    def verify_signature(self):
        self.clear_screen()
        self.print_header()
        print("VERIFICAR FIRMA DIGITAL")
        
        print("\nOpciones para obtener la llave pública:")
        print("1. Pegar manualmente la llave PEM")
        print("2. Cargar desde archivo .pem")
        
        option = input("Seleccione opción (1/2): ").strip()
        
        public_key_pem = ""
        
        if option == "1":
            print("\nPegue la llave pública PEM completa (incluyendo -----BEGIN PUBLIC KEY----- y -----END PUBLIC KEY-----):")
            public_key_pem = input().strip()
        elif option == "2":
            filename = input("Nombre del archivo .pem (ej: public_key_Director.pem): ").strip()
            try:
                with open(filename, 'r') as f:
                    public_key_pem = f.read()
                print("✓ Llave pública cargada desde archivo")
            except FileNotFoundError:
                print(f"✗ No se pudo encontrar el archivo {filename}")
                input("\nPresione Enter para continuar...")
                return
        else:
            print("Opción inválida")
            input("\nPresione Enter para continuar...")
            return
        
        if not public_key_pem:
            print("No se proporcionó una llave pública válida")
            input("\nPresione Enter para continuar...")
            return
        
        message = input("\nMensaje firmado: ").strip()
        signature_b64 = input("Firma (base64): ").strip()
        
        try:
            valid = self.system.verify_signature(public_key_pem, message, signature_b64)
            if valid:
                print("\n✓ La firma es VÁLIDA.")
            else:
                print("\n✗ La firma es INVÁLIDA.")
        except Exception as e:
            print(f"✗ Error verificando firma: {e}")
        
        input("\nPresione Enter para continuar...")
    
    def config_menu(self):
        while True:
            self.clear_screen()
            self.print_header()
            print("CONFIGURACIÓN")
            print("1. Guardar llaves públicas")
            print("2. Cargar llaves públicas")
            print("3. Cargar llave privada local")
            print("4. Volver al menú principal")
            
            choice = input("Seleccione una opción: ").strip()
            
            if choice == "1":
                filename = input("Nombre del archivo (public_keys.json): ").strip() or "public_keys.json"
                self.system.save_public_keys_to_file(filename)
                print("✓ Llaves públicas guardadas")
                input("Presione Enter para continuar...")
            elif choice == "2":
                filename = input("Nombre del archivo (public_keys.json): ").strip() or "public_keys.json"
                if self.system.load_public_keys_from_file(filename):
                    print("✓ Llaves públicas cargadas")
                else:
                    print("✗ Archivo no encontrado")
                input("Presione Enter para continuar...")
            elif choice == "3":
                user_id = input("ID de usuario para cargar llave privada: ").strip()
                if user_id:
                    if self.system.load_privk(user_id):
                        self.current_user = user_id
                        self.system.user_id = user_id
                        print(f"✓ Llave privada de {user_id} cargada")
                    else:
                        print("✗ No se encontró llave privada para ese usuario")
                input("Presione Enter para continuar...")
            elif choice == "4":
                break
            else:
                input("Opción inválida. Presione Enter para continuar...")
    
    def change_user(self):
        self.clear_screen()
        self.print_header()
        new_user = input("Nuevo nombre de usuario: ").strip()
        if new_user:
            self.current_user = new_user
            self.system.user_id = new_user
            print(f"Usuario cambiado a: {new_user}")
            
            # Intentar cargar llave privada del nuevo usuario
            if self.system.load_privk(new_user):
                print(f"✓ Llave privada de {new_user} cargada automáticamente")
            else:
                print(f"ℹ No se encontró llave privada existente para {new_user}")
        input("Presione Enter para continuar...")

if __name__ == "__main__":
    app = ConsoleInterface()
    app.main_menu()



    
    # def add_member_key(self):
    #     self.clear_screen()
    #     self.print_header()
    #     print("AGREGAR LLAVE PÚBLICA DE MIEMBRO")
        
    #     member_id = input("ID del miembro: ").strip()
    #     public_key_pem = input("Pegue la llave pública PEM: ").strip()
        
    #     if self.system.add_team_member_public_key(member_id, public_key_pem):
    #         print(f"✓ Llave pública de {member_id} agregada exitosamente")
    #     else:
    #         print("✗ Error al agregar la llave pública")
        
    #     input("\nPresione Enter para continuar...")
    
    # def distribute_symmetric_key(self):
    #     self.clear_screen()
    #     self.print_header()
    #     print("GENERAR Y DISTRIBUIR LLAVE SIMÉTRICA")
        
    #     if not self.system.team_public_keys:
    #         print("No hay miembros en el equipo. Agregue primero algunas llaves públicas.")
    #         input("\nPresione Enter para continuar...")
    #         return
        
    #     key_name = input("Nombre para esta llave simétrica: ").strip()
    #     symmetric_key = self.system.generate_symmetric_key()
        
    #     print(f"\nLlave simétrica generada: {base64.b64encode(symmetric_key).decode('utf-8')[:30]}...")
    #     print("\nLlaves encriptadas para cada miembro:")
        
    #     for member_id in self.system.team_public_keys.keys():
    #         try:
    #             encrypted_key = self.system.encrypt_symmetric_key(member_id, symmetric_key)
    #             print(f"\n{member_id}:")
    #             print(f"  {encrypted_key}")
    #         except Exception as e:
    #             print(f"✗ Error encriptando para {member_id}: {e}")
        
    #     self.system.symmetric_keys[key_name] = base64.b64encode(symmetric_key).decode('utf-8')
    #     input("\nPresione Enter para continuar...")
    
    # def view_team_members(self):
    #     self.clear_screen()
    #     self.print_header()
    #     print("MIEMBROS DEL EQUIPO")
        
    #     if not self.system.team_public_keys:
    #         print("No hay miembros en el equipo.")
    #     else:
    #         for member_id in self.system.team_public_keys.keys():
    #             print(f"• {member_id}")
        
    #     input("\nPresione Enter para continuar...")
    