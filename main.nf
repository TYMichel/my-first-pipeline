// For quality control 

process QC {
    //script: println "Entering the Quality Control process  ! \n "
    container 'qc-image'
    input:  path './data/*'
    output: path './data/output/*.html'
    script: "fastqc './data/*'"
}