acl = int(input("Introduzca el número de ACL IPv4: "))

if (acl >= 1 and acl <= 99) or (acl >= 1300 and acl <= 1999):
    print(f"La ACL {acl} es una ACL Estándar.")
elif (acl >= 100 and acl <= 199) or (acl >= 2000 and acl <= 2699):
    print(f"La ACL {acl} es una ACL Extendida.")
else:
    print("El número ingresado no corresponde a una ACL.")