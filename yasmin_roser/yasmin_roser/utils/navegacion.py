
import yaml


def lidar_callback(msg):
    global lidar_ranges
    lidar_ranges = msg.ranges

def leer_destinos(positions_yaml):
    try:
        with open(positions_yaml, "r") as file:
            data = yaml.safe_load(file)
        return data['destinos']
    except Exception as e:
        print(f"Error leyendo el archivo YAML: {e}")
        return []