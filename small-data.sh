#!/bin/bash

# Script to get small data for testing.

mkdir -p ~/bioinformatics/my-first-pipeline/nf_test_data/human && cd ~/bioinformatics/my-first-pipeline/nf_test_data/human

# Download paired-end FASTQs
curl -LO https://raw.githubusercontent.com/nf-core/test-datasets/modules/data/genomics/homo_sapiens/illumina/fastq/test_1.fastq.gz
curl -LO https://raw.githubusercontent.com/nf-core/test-datasets/modules/data/genomics/homo_sapiens/illumina/fastq/test_2.fastq.gz

# Download matching mini reference FASTA
curl -LO https://raw.githubusercontent.com/nf-core/test-datasets/modules/data/genomics/homo_sapiens/genome/genome.fasta
