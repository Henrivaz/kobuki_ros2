# kobuki_nav2

Pacote de exemplo para mapping e Nav2 para robô Kobuki.

O objetivo deste pacote é fornecer launch files e parâmetros mínimos para:

- Fazer mapeamento com `slam_toolbox` (launch `mapping_launch.py`).
- Trazer Nav2 usando o `nav2_bringup` e um arquivo de parâmetros local (launch `nav2_bringup_launch.py`).

Pressupostos razoáveis (adaptações podem ser necessárias):

- O seu robô já está publicando tópicos essenciais: `/scan` (sensor_msgs/LaserScan), `tf` (frames base_footprint/odom), e odometria em `odom`.
- Você tem os pacotes `slam_toolbox` e `nav2_bringup` instalados no seu ambiente ROS2.

Como usar

1. Build no workspace (a partir do diretório do workspace):

```bash
cd /home/lognav/kobuki_ros2
colcon build --packages-select kobuki_nav2
source install/setup.zsh
```

2. Mapeamento (online) com slam_toolbox:

```bash
ros2 launch kobuki_nav2 mapping_launch.py
```

3. Trazer Nav2 (após ter um map.yaml salvo):

Edite `params/nav2_params.yaml` para apontar `map_server` para o seu `map.yaml`, então rode:

```bash
ros2 launch kobuki_nav2 nav2_bringup_launch.py
```

Observações e próximos passos

- Ajuste `params/*.yaml` (frames, tópico do laser, uso de sim_time) conforme seu robô.
- Integre o launch do seu driver/bringup do Kobuki se precisar iniciar sensores/odom/tf aqui mesmo.
- Posso adaptar esses arquivos para sua distribuição ROS2 específica (Foxy/Galactic/Humble) e integrar com o bringup existente do seu repositório se você quiser; diga qual distro você usa.
