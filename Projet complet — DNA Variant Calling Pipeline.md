# Projet complet — DNA Variant Calling Pipeline

Nov 6, 2026 · @Mike

## Vision

Ce projet est un pipeline de variant calling conforme aux GATK Best Practices : contrôle qualité, alignement sur GRCh38, appel des variants, annotation fonctionnelle, tests automatisés et CI. Il reste un pipeline de démonstration, pas un outil clinique.

## Pipeline complet

1. **Contrôle qualité** : FastQC sur les reads bruts.
2. **Trimming** : fastp (adaptateurs, filtre qualité).
3. **Alignement** : BWA-MEM sur GRCh38.
4. **Post-alignement** : samtools (tri, index), Picard MarkDuplicates.
5. **Recalibration** : GATK BaseRecalibrator et ApplyBQSR, avec known-sites.
6. **Appel des variants** : GATK HaplotypeCaller, sortie GVCF ou VCF.
7. **Filtrage** : filtrage dur, ou VQSR sur jeux suffisamment grands.
8. **Annotation** : SnpEff ou VEP.
9. **Rapport** : MultiQC.

## Stack complète

| Outil | Rôle |
| --- | --- |
| Nextflow DSL2 | Orchestration, canaux, reprise sur erreur |
| Docker (BioContainers) | Un conteneur par outil, versions épinglées |
| Bash | Corps des process, scripts d'exécution |
| Python | Parsing du VCF, statistiques, graphes (pysam, pandas) |
| Git / GitHub Actions | Versionnement et CI |
| nf-test | Tests des process et du workflow |

## Ingénierie

- Profils `docker`, `test` et `slurm` : logique séparée de l'environnement d'exécution.
- Tests `nf-test` sur les process clés et sur un run complet du profil `test`.
- CI GitHub Actions qui lance le profil `test` à chaque push.
- README avec le DAG du pipeline, les paramètres et une commande de lancement en une ligne.
- Gestion des ressources (`cpus`, `memory`) et reprise avec `-resume`.

## Feuille de route

1. Valider le MVP : FastQC, BWA-MEM, samtools, bcftools, avec profils et conteneurs.
2. Ajouter fastp et Picard MarkDuplicates.
3. Remplacer bcftools par GATK HaplotypeCaller, avec BQSR.
4. Ajouter le filtrage et l'annotation (SnpEff ou VEP).
5. Ajouter `nf-test` et la CI GitHub Actions.
