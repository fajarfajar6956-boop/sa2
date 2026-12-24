sudo apt update
sudo apt install -y build-essential binutils-arm-none-eabi gcc-arm-none-eabi libpng-dev libarchive-tools
git clone https://github.com/SAT-R/agbcc ~/agbcc
cd ~/agbcc && ./build.sh && ./install.sh /workspaces/sa2 && cd /workspaces/sa2 && make -j4
