import shutil

from subprocess import run, CalledProcessError
from pathlib import Path
from time import sleep

pacman_packages = Path("./pacman.txt")
yay_packages    = Path("./yay.txt")
yay_git_folder  = Path("./yay")

def main():
    try:
        input("Updating the system. Press any key to continue. ")
        syu()
        
        input("Updating the system fonts. Press any key to continue. ")
        fonts()
        
        input("Updating the /etc/pacman.conf file. Press any key to continue. ")
        add_multilib()
        syu()
        
        input("Downloading the pacman packages. Press any key to continue. ")
        download_pacman_packages()
        
        input("Downloading and installing the yay. Press any key to continue. ")
        install_yay()

        input("Downloading the yay packages. Press any key to continue. ")
        download_yay_packages()

        input("Changing the shell to zsh. Press any key to continue. ")
        zsh()
        
        input("Updating the zsh theme. Press any key to continue. ")
        zsh_theme()

        input("\nStarting the udisk service. Press any key to continue. ")
        udisk()
        
        input("Starting the atrium service. Press any key to continue. ")
        atrium()

        input_bluez = input("Press y/Y to install bluetooth and start the service. ")

        if input_bluez.strip().lower() == "y":
            bluez() 
        
        input_ckb = input("Press y/Y to install ckb-next-daemon and start the service.")

        if input_ckb.strip().lower() == "y":
            ckb()

        input("Copying the config folders to $USER/.config. Press any key to continue.")
        config_files()

    except CalledProcessError as e:
        print(f"Erro: {e.returncode}")
    
def zsh():
    run(
        ["chsh", "-s", "/bin/zsh"],
        check=True
    )

def zsh_theme():
    run(
        ["sudo", "tee", "-a", "/home/tocaiald/.zshrc"],
        input="source /usr/share/zsh-theme-powerlevel10k/powerlevel10k.zsh-theme",
        text=True,
        check=True
    )

def fonts():    
    fonts_folder    = Path("./fonts")
    fonts_destiny   = Path("/home/tocaiald/.local/share/fonts")

    fonts_destiny.mkdir(exist_ok=True, parents=True)

    for ttf in fonts_folder.glob("*.ttf"):
        shutil.copy(ttf, fonts_destiny / ttf.name)

    run(
        ["sudo", "fc-cache", "-fv"],
        check=True
    )

def config_files():
    config_folder   = Path("./config")
    config_destiny  = Path("/home/tocaiald/.config")

    config_destiny.mkdir(exist_ok=True, parents=True)

    for item in config_folder.iterdir():
        if item.is_dir():
            shutil.copytree(item, config_destiny / item.name, dirs_exist_ok=True)
        else:
            shutil.copy2(item, config_destiny / item.name)


def bluez():
    run(
        ["sudo", "systemctl", "enable", "--now", "bluetooth.service"],
        check=True
    )

def udisk():
    run(
        ["sudo", "systemctl", "enable", "--now", "udisks2"],
        check=True
    )

def ckb():
    run(
        ["sudo", "systemctl", "enable", "--now", "ckb-next-daemon"],
        check=True
    )

def atrium():
    run(
        ["sudo", "systemctl", "enable", "--now", "atrium"],
        check=True
    )

def download_pacman_packages():        
    pacotes = pacman_packages.read_text("utf-8").splitlines()

    run(
        ["sudo", "pacman", "-S", "--needed", *pacotes],
        check=True
    )

def download_yay_packages():
    pacotes = yay_packages.read_text("utf-8").splitlines()

    run(
        ["yay", "-S", "--needed", *pacotes],
        check=True
    )

def add_multilib():
    run(
        ["sudo", "tee", "-a", "/etc/pacman.conf"],
        input="\n[multilib]\nInclude = /etc/pacman.d/mirrorlist\n",
        text=True,
        check=True
    )

def syu():
    run(
        ["sudo", "pacman", "-Syu"],
        check=True
    )    

def install_yay():
    run(
        ["git", "clone", "https://aur.archlinux.org/yay.git"],
        check=True
    )    

    run(
        ["makepkg", "-si"],
        cwd=yay_git_folder,
        check=True
    )    

if __name__ == "__main__":
    main()