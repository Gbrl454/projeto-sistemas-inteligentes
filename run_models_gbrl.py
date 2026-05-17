import subprocess

notebooks = [
    "./modelos/densenet169/train.ipynb",  #
    "./modelos/efficientnet_v2_m/train.ipynb",  #
    "./modelos/efficientnet_v2_s/train.ipynb",  #
    "./modelos/inception_v3/train.ipynb",  #
    "./modelos/vgg19/train.ipynb",  #
]

for notebook in notebooks:
    print(f"Executando: {notebook}")

    subprocess.run(["jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", notebook])
