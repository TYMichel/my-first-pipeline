# DNA Variant Calling Pipeline

Pipeline d'appel de variants ADN, des reads bruts (FASTQ) aux variants annotés (VCF). Il est orchestré avec Nextflow DSL2 et conteneurisé avec Docker. Il vise à suivre les GATK Best Practices, avec un alignement sur le génome humain de référence GRCh38.

> Projet de démonstration : ce n'est pas un outil clinique.

## État actuel

**En construction : le pipeline n'est pas encore exécutable** (`main.nf` est vide).

Le dépôt contient pour l'instant :

- un petit jeu de données de test ;
- une exploration en Python des scores de qualité Phred : décodage depuis l'ASCII et longueur des reads.

## Pipeline prévu

```mermaid
flowchart TD
    reads[Reads FASTQ] --> fastqc[FastQC]
    reads --> fastp[fastp]
    fastp --> bwa[BWA-MEM sur GRCh38]
    bwa --> sort[samtools : tri et index]
    sort --> markdup[Picard MarkDuplicates]
    markdup --> bqsr[GATK BaseRecalibrator et ApplyBQSR]
    bqsr --> hc[GATK HaplotypeCaller]
    hc --> filter[Filtrage dur ou VQSR]
    filter --> annot[SnpEff ou VEP]
    annot --> vcf[VCF annoté]
    fastqc --> multiqc[Rapport MultiQC]
    fastp --> multiqc
    markdup --> multiqc
```

| Étape | Outil | Rôle |
| --- | --- | --- |
| Contrôle qualité | FastQC | Évaluer la qualité des reads bruts |
| Trimming | fastp | Retirer les adaptateurs, filtrer sur la qualité |
| Alignement | BWA-MEM | Aligner les reads sur GRCh38 |
| Post-alignement | samtools, Picard MarkDuplicates | Trier, indexer, marquer les duplicats |
| Recalibration | GATK BaseRecalibrator, ApplyBQSR | Corriger les scores de qualité à l'aide de variants connus |
| Appel des variants | GATK HaplotypeCaller | Produire un GVCF ou un VCF |
| Filtrage | Filtrage dur ou VQSR | Écarter les variants peu fiables (VQSR sur les jeux assez grands) |
| Annotation | SnpEff ou VEP | Prédire l'effet fonctionnel des variants |
| Rapport | MultiQC | Regrouper les métriques de qualité |

## Données de test

Les fichiers de `nf_test_data/human/` proviennent de [nf-core/test-datasets](https://github.com/nf-core/test-datasets) :

- `test_1.fastq.gz` et `test_2.fastq.gz` : 266 736 paires de reads Illumina, aussi présentes décompressées ;
- `genome.fasta` : extrait d'environ 40 kb du chromosome 22, qui sert de mini-référence.

Pour les télécharger à nouveau :

```bash
bash small-data.sh
```

Le script écrit dans `~/bioinformatics/my-first-pipeline/nf_test_data/human`. Si le dépôt est cloné ailleurs, il faut adapter ce chemin.

## Structure du dépôt

```text
.
├── main.nf                        # Workflow Nextflow (vide pour l'instant)
├── small-data.sh                  # Téléchargement des données de test
├── nf_test_data/human/            # Reads et mini-référence
├── phred-score.py                 # Décodage des scores Phred
├── phred-garbage-notebook.ipynb   # Notebook brouillon
├── phred-scores-test-2.txt        # Scores Phred encodés en ASCII
├── numerical-phred-scores-all.txt # Scores Phred décodés
└── questions.md                   # Questions notées en cours de projet
```

## Stack

| Outil | Rôle | Statut |
| --- | --- | --- |
| Python (pandas, NumPy) | Exploration des scores Phred | Utilisé |
| Bash | Téléchargement des données, corps des process | Utilisé en partie |
| Nextflow DSL2 | Orchestration, reprise avec `-resume` | Prévu |
| Docker (BioContainers) | Un conteneur par outil, versions épinglées | Prévu |
| Python (pysam, pandas) | Lecture du VCF, statistiques, graphes | Prévu |
| nf-test | Tests des process et du workflow | Prévu |
| GitHub Actions | CI à chaque push | Prévu |

Le pipeline aura trois profils d'exécution : `docker`, `test` et `slurm`.

## Feuille de route

- [ ] MVP : FastQC, BWA-MEM, samtools et bcftools, avec profils et conteneurs
- [ ] Ajout de fastp et de Picard MarkDuplicates
- [ ] Remplacement de bcftools par GATK HaplotypeCaller, avec BQSR
- [ ] Filtrage et annotation (SnpEff ou VEP)
- [ ] Tests `nf-test` et CI GitHub Actions

La vision complète est décrite dans [Projet complet — DNA Variant Calling Pipeline](<Projet complet — DNA Variant Calling Pipeline.md>).
