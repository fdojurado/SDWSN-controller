# Cooja image for the simulations.
# The Cooja version used here (2022) needs Java 17, and the current
# contiker/contiki-ng image ships a newer one. run-cooja.py starts Cooja
# through sudo, which drops JAVA_HOME, so java and javac are also linked.
FROM contiker/contiki-ng:latest
USER root
RUN apt-get update -qq \
 && apt-get install -y -qq --no-install-recommends openjdk-17-jdk-headless \
 && for t in java javac; do ln -sf /usr/lib/jvm/java-17-openjdk-amd64/bin/$t /usr/local/bin/$t; done \
 && rm -rf /home/user/.cache /var/lib/apt/lists/*
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
