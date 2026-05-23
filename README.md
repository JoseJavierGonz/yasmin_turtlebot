
# Yasmin TurtleBot Navigation ROS 2 

Proyecto de navegacion autonoma para TurtleBot3 usando una mquina de estados con Yasmin. El sistema escucha un destino, navega con Nav2, y pregunta si continuar con otro punto definido en un YAML.

## Resumen

- FSM con Yasmin y estados de voz/navegacion.
- Integracion con Nav2 (`navigate_to_pose`).
- Destinos configurables en YAML.
- Feedback de navegacion y posiblidad de cambiar planner.

## Funcionamiento

Flujo principal:

1. `INICIAR`: el robot pide un destino.
2. `ESCUCHAR_DESTINO`: reconocimiento de voz.
3. `NAVEGAR`: accion `NavigateToPose`.
4. `PREGUNTAR_CONTINUAR`: continuar o finalizar.

## Tecnologias

- ROS 2 (rclpy)
- Nav2 + nav2_simple_commander
- Yasmin / yasmin_ros / yasmin_viewer
- gTTS + SpeechRecognition
- YAML para configuracion de destinos

## Estructura

```
yasmin_roser/
	launch/
		navigation_yasmin.launch.py
	yasmin_roser/
		navigation_yasmin.py
		config/positions.yaml
		estados/
			cambiar_planner.py
			escuchar.py
			hablar.py
			navegar.py
			preguntar_continuar.py
		utils/
			navegacion.py
			planner.py
			voz.py
```

## Configuracion de destinos

Edita los destinos en [yasmin_roser/yasmin_roser/config/positions.yaml](yasmin_roser/yasmin_roser/config/positions.yaml).

Ejemplo:

```yaml
destinos:
	- nombre: "Universidad"
		posicion:
			x: 1.0
			y: 2.0
			z: 0.0
		orientacion:
			x: 0.0
			y: 0.0
			z: 0.0
			w: 1.0
```

## Requisitos principales:

- ROS 2 con Nav2
- TurtleBot3 (real o simulacion)
- Paquetes: `gtts`, `speechrecognition`, `expiringdict`
- Reproductor MP3 local (ej. `mpg321`)

## Build y ejecucion:

```bash
colcon build --packages-select yasmin_roser
source install/setup.bash
ros2 launch yasmin_roser navigation_yasmin.launch.py
```


