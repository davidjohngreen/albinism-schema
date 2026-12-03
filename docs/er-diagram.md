```mermaid
erDiagram
Dataset {
    uriorcurie id  
    string schema_version  
    string title  
}
Diagnosis {
    float age_at_diagnosis  
    AlbinismDiseaseEnum disease  
}
Genotype {
    ZygosityEnum zygosity  
}
Measurement {
    AnatomyEnum anatomical_site  
    AssayEnum assay  
    LateralityEnum laterality  
    string method  
    UnitEnum unit  
    float value  
}
Participant {
    uriorcurie id  
    SexEnum sex  
    integer year_of_birth  
}
PhenotypicFeature {
    AnatomyEnum anatomical_site  
    boolean excluded  
    AlbinismPhenotypeEnum phenotype  
}
Provenance {
    date curation_date  
    string curation_notes  
    string curator  
    EvidenceEnum evidence  
    string source_id  
    SourceTypeEnum source_type  
}
Variant {
    uriorcurie id  
    AcmgClassificationEnum acmg_classification  
    GeneEnum gene  
    string hgvs_c  
    string hgvs_p  
    string transcript  
}
Visit {
    uriorcurie id  
    float age_at_visit  
    date visit_date  
}

Dataset ||--}o Variant : "variants"
Dataset ||--}| Participant : "participants"
Diagnosis ||--|| Provenance : "provenance"
Genotype ||--|| Provenance : "provenance"
Genotype ||--|| Variant : "variant"
Participant ||--|| Provenance : "provenance"
Participant ||--}o Diagnosis : "diagnoses"
Participant ||--}o Genotype : "genotypes"
Participant ||--}o PhenotypicFeature : "phenotypic_features"
Participant ||--}o Visit : "visits"
PhenotypicFeature ||--|| Provenance : "provenance"
Variant ||--|| Provenance : "provenance"
Visit ||--|| Provenance : "provenance"
Visit ||--}o Measurement : "measurements"

```

