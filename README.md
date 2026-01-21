# 📚 Gestión de Tareas Educativas (Django + PostgreSQL)

Aplicación web desarrollada con **Django** y **PostgreSQL** para la gestión de tareas en un entorno educativo.  
El sistema permite diferenciar roles de **alumno** y **profesor**, gestionando tareas con distintos flujos de validación según el tipo y el rol del usuario.

---

## 🚀 Funcionalidades principales

### 👤 Gestión de usuarios
- Registro de usuarios con rol **Alumno** o **Profesor**
- Autenticación (login / logout)
- Perfil de usuario
- Listado de usuarios (solo usuarios autenticados)

### 📝 Gestión de tareas
- Creación de tareas por parte de los usuarios
- Tipos de tareas:
  - Individuales
  - Grupales
  - Evaluables
- Flujo de validación según el rol:
  - El **alumno** puede completar tareas que no requieren validación
  - El **profesor** valida las tareas evaluables
- Visualización de tareas pendientes de validación

---

## 🧩 Roles del sistema

### 👨‍🎓 Alumno
- Crear tareas
- Visualizar tareas asignadas
- Completar tareas no evaluables

### 👨‍🏫 Profesor
- Crear tareas
- Validar tareas evaluables
- Ver tareas pendientes de validación

---

## 🌐 Rutas de la aplicación

### 🔐 Autenticación y usuarios

| Funcionalidad | URL |
|---------------|-----|
| Registro | `/accounts/register/` |
| Login | `/accounts/login/` |
| Logout | `/accounts/logout/` |
| Perfil | `/accounts/profile/` |
| Listado de usuarios | `/accounts/users/` |

---

### 📋 Tareas

| Funcionalidad | URL |
|---------------|-----|
| Listar tareas | `/tasks/` |
| Crear tarea | `/tasks/crear/` |
| Completar tarea (Alumno) | `/tasks/completar/<id>/` |
| Validar tarea (Profesor) | `/tasks/validar/<id>/` |
| Tareas pendientes | `/tasks/pendientes/` |

---

## 🛠️ Tecnologías utilizadas

- **Python 3.10**
- **Django 5**
- **PostgreSQL**
- **HTML5 + CSS (Bootstrap)**
- **Git & GitHub**

---
```plaintext
gestion_tareas/
├── accounts/
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ └── templates/
│
├── tasks/
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ └── templates/
│
├── gestion_tareas/
│ ├── settings.py
│ ├── urls.py
│ └── views.py
│
└── manage.py
```


---

## ✅ Estado del proyecto

✔️ Autenticación y roles  
✔️ Gestión de tareas  
✔️ Validación según rol  
✔️ PostgreSQL configurado  
✔️ Listo para ampliaciones (permisos, estilos, tests)

---

## 📌 Autor

Proyecto desarrollado como práctica académica para la gestión de tareas educativas con Django. Desarrollo Web Entorno Servidor



## 📂 Estructura del proyecto

