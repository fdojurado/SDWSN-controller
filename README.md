# ELISE: SDN controller with RL-based TSCH slotframe adaptation for IoT networks

[![License: BSD 3-Clause](https://img.shields.io/badge/license-BSD%203--Clause-brightgreen.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/fdojurado/SDWSN-controller)](https://github.com/fdojurado/SDWSN-controller/releases/latest)
[![Last commit](https://img.shields.io/github/last-commit/fdojurado/SDWSN-controller)](https://github.com/fdojurado/SDWSN-controller/commits/main)
[![DOI](https://img.shields.io/badge/DOI-10.1109%2FJSYST.2024.3371429-blue)](https://doi.org/10.1109/JSYST.2024.3371429)

Reference implementation for the paper *ELISE: A Reinforcement Learning Framework to Optimize the Slotframe Size of the TSCH Protocol in IoT Networks* (IEEE Systems Journal, 2024).

ELISE is built upon multidisciplinary research efforts of Software-Defined Networking (SDN), Wireless Sensor Networks (WSNs), and Machine Learning (ML).

The ELISE project comprises two main components: [SDWSN Network OS](https://github.com/fdojurado/contiki-ng) and the SDWSN controller.

## Quick start: replay the paper's evaluation

You can run the trained agent of the paper on your computer, without a testbed, Cooja or Docker. You need Python 3.10.

```bash
git clone https://github.com/fdojurado/SDWSN-controller.git
cd SDWSN-controller
python3.10 -m venv .venv
source .venv/bin/activate
pip install .
python tutorials/reinforcement-learning/elise/replay.py
```

The submodules are not needed for this. The script prints the slotframe size that the agent chooses for each priority:

| Priority | Agent on the fitted curves | Paper (Sec. VI-D) |
|---|---|---|
| Balanced | 18 (17 and 19) | 18 |
| Delay | 10.5 (10 and 11) | 11 |
| Power | 34 | 34 |
| Reliability | 12 (11 and 13) | 12 |

* The agent is the one that ran on the FIT IoT-LAB testbed. The network is replaced by the curves fitted to its measurements (Fig. 6), so the script does not measure power, delay or reliability.
* The agent often switches between two neighboring sizes, so the first column is an average of the last ten decisions.
* The agents in `test`, `training` and `long-run` are later ones, trained on other curves. They choose other sizes.
* Use `--weights 0.6 0.2 0.2` to try your own weights for power, delay and reliability. The agent was only trained with the four sets of the paper.
* Use `--output decisions.csv` to save every decision.

## SDWSN Controller

The SDWSN controller features the main functionalities described below:

* Multiple controller types including a container controller for the Cooja network simulator (Only docker is supported) and a controller for FIT IoT LAB platforms.
* A Reinforcement learning module to manage the environment, reward processing, and so on.
* A MongoDB database that stores network information.
* TSCH module for designing and building schedules.
* Routing module to manage routing paths of the SDWSN.
* Serial interface that handles the communication with the sink node of the SDWSN.
* Packet processing module that contains a packet dissector to pack and unpack packets from the SDWSN.
* A network reconfiguration module that handles the configuration functions of the network.

## SDWSN Network OS

The SDWSN protocol, also called "**Contiki-NG-SDWSN**", is the protocol that runs on the network infrastructure or constrained devices and on the edge controller. More info can be found at https://github.com/fdojurado/contiki-ng


This repository has all components added as submodules, and it also has scripts to automate experiments in the FIT IoT LAB platform. 

## Documentation

* GitHub repository: https://github.com/fdojurado/SDWSN-controller
* GitHub repository: https://github.com/fdojurado/contiki-ng
* Documentation: http://sdwsn-controller.readthedocs.io/
<!-- * Web site: http://contiki-ng.org -->
<!-- * Nightly testbed runs: https://contiki-ng.github.io/testbed -->

Questions and discussion: https://github.com/fdojurado/SDWSN-controller/discussions

## License

[BSD 3-Clause License](LICENSE)

## Citation

If you use ELISE in your research, please cite:

```bibtex
@article{jurado2024elise,
  author  = {Jurado-Lasso, F. Fernando and Barzegaran, Mohammadreza and Jurado, Jesus Fabian and Fafoutis, Xenofon},
  title   = {{ELISE}: A Reinforcement Learning Framework to Optimize the Slotframe Size of the {TSCH} Protocol in {IoT} Networks},
  journal = {IEEE Systems Journal},
  year    = {2024},
  volume  = {18},
  number  = {2},
  pages   = {1068--1079},
  doi     = {10.1109/JSYST.2024.3371429}
}
```

The underlying SDN framework comes from my PhD thesis, *A software-defined networking framework for IoT* (University of Melbourne): http://hdl.handle.net/11343/243063
