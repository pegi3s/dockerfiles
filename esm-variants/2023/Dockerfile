#
#   Copyright 2018-2026 Hugo López-Fernández, Pedro M. Ferreira, Miguel
#   Reboiro-Jato, Cristina P. Vieira, and Jorge Vieira
#
#   Licensed under the Apache License, Version 2.0 (the "License");
#   you may not use this file except in compliance with the License.
#   You may obtain a copy of the License at
#
#       http://www.apache.org/licenses/LICENSE-2.0
#
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS,
#   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#   See the License for the specific language governing permissions and
#   limitations under the License.
#

FROM ubuntu:24.04

ENV TORCH_HOME=/opt/torch-cache

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip git \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --break-system-packages \
    --index-url https://download.pytorch.org/whl/cpu \
    torch==2.3.1

RUN pip install --no-cache-dir --break-system-packages \
    tqdm==4.66.5 \
    numpy==1.26.4 \
    pandas==2.2.2 \
    biopython==1.83 \
    fair-esm==0.4.2
    
# Pre-download the ESM GitHub archive into $TORCH_HOME/hub/main.zip
RUN mkdir -p "${TORCH_HOME}/hub" \
    && python3 -c "import os, urllib.request; urllib.request.urlretrieve('https://github.com/facebookresearch/esm/zipball/main', os.path.join(os.environ['TORCH_HOME'], 'hub', 'main.zip'))" \
    && chmod -R a+rX "${TORCH_HOME}"

# Pre-download esm1b_t33_650M_UR50S and its contact-regression weights into $TORCH_HOME
RUN python3 -c "import os, esm; os.makedirs(os.environ['TORCH_HOME'], exist_ok=True); esm.pretrained.esm1b_t33_650M_UR50S()" \
    && chmod -R a+rX /opt/torch-cache

COPY esm_variants_utils.py /usr/local/bin/esm_variants_utils.py
COPY esm_score_missense_mutations.py /usr/local/bin/esm_score_missense_mutations.py
COPY esm_score_multi_residue_mutations.py /usr/local/bin/esm_score_multi_residue_mutations.py
COPY main.py /usr/local/bin/main.py

CMD ["python3", "/usr/local/bin/main.py"]




