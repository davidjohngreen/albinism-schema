from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "0.1.0"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'albinism_schema',
     'default_range': 'string',
     'description': 'A LinkML schema for harmonised albinism phenotype, biomarker '
                    'and genotype data.\n'
                    'Diseases are bound to MONDO, phenotypes to HPO, anatomy to '
                    'UBERON, units to UO,\n'
                    'zygosity to GENO, evidence to ECO and genes to HGNC. All '
                    'example data are synthetic.',
     'id': 'https://w3id.org/davidjohngreen/albinism-schema',
     'imports': ['linkml:types'],
     'license': 'Apache-2.0',
     'name': 'albinism-schema',
     'prefixes': {'ECO': {'prefix_prefix': 'ECO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/ECO_'},
                  'GENO': {'prefix_prefix': 'GENO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/GENO_'},
                  'HGNC': {'prefix_prefix': 'HGNC',
                           'prefix_reference': 'http://identifiers.org/hgnc/'},
                  'HP': {'prefix_prefix': 'HP',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/HP_'},
                  'MONDO': {'prefix_prefix': 'MONDO',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/MONDO_'},
                  'PATO': {'prefix_prefix': 'PATO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/PATO_'},
                  'UBERON': {'prefix_prefix': 'UBERON',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/UBERON_'},
                  'UO': {'prefix_prefix': 'UO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/UO_'},
                  'albinism_schema': {'prefix_prefix': 'albinism_schema',
                                      'prefix_reference': 'https://w3id.org/davidjohngreen/albinism-schema/'},
                  'dcterms': {'prefix_prefix': 'dcterms',
                              'prefix_reference': 'http://purl.org/dc/terms/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'prov': {'prefix_prefix': 'prov',
                           'prefix_reference': 'http://www.w3.org/ns/prov#'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'}},
     'see_also': ['https://davidjohngreen.github.io/albinism-schema'],
     'source_file': 'src/albinism_schema/schema/albinism_schema.yaml',
     'title': 'Albinism phenotype and biomarker schema'} )

class AlbinismDiseaseEnum(str, Enum):
    """
    Albinism subtypes, bound to MONDO.
    """
    oculocutaneous_albinism_type_1A = "OCA1A"
    oculocutaneous_albinism_type_1B = "OCA1B"
    oculocutaneous_albinism_type_2 = "OCA2"
    oculocutaneous_albinism_type_3 = "OCA3"
    oculocutaneous_albinism_type_4 = "OCA4"
    X_linked_recessive_ocular_albinism = "OA1"
    oculocutaneous_albinism = "OCA_unspecified"
    """
    Use when the subtype is not known (broader term).
    """


class AlbinismPhenotypeEnum(str, Enum):
    """
    Curated subset of HPO terms used in albinism. All must sit under Phenotypic abnormality (HP:0000118); see EyePhenotypeDynamicEnum.
    """
    Hypoplasia_of_the_fovea = "foveal_hypoplasia"
    Nystagmus = "nystagmus"
    Iris_transillumination_defect = "iris_transillumination_defect"
    Fundus_hypopigmentation = "fundus_hypopigmentation"
    Reduced_visual_acuity = "reduced_visual_acuity"
    Strabismus = "strabismus"
    Photophobia = "photophobia"
    Optic_nerve_misrouting = "optic_nerve_misrouting"
    Hypopigmentation_of_the_skin = "skin_hypopigmentation"
    Hypopigmentation_of_hair = "hair_hypopigmentation"


class EyePhenotypeDynamicEnum(str):
    """
    Dynamic enum: any descendant of Abnormality of the eye. Not used as a range yet, because linkml-validate cannot expand it without an ontology backend; scripts/check_terms.py enforces the same rule for the static enum.
    """
    pass


class AnatomyEnum(str, Enum):
    """
    Anatomical sites, bound to UBERON.
    """
    fovea_centralis = "fovea_centralis"
    macula_lutea = "macula_lutea"
    retina = "retina"
    iris = "iris"
    eye = "eye"
    optic_chiasma = "optic_chiasma"
    skin_of_body = "skin_of_body"
    strand_of_hair = "hair"


class AssayEnum(str, Enum):
    """
    Assays measured. Local terms: no suitable assay term was found in the ontologies checked (see docs/decisions/0002-assay-terms.md).
    """
    visual_acuity = "visual_acuity"
    """
    Best-corrected distance visual acuity.
    """
    foveal_pit_depth = "foveal_pit_depth"
    """
    Depth of the foveal pit measured on OCT.
    """
    foveal_hypoplasia_grade = "foveal_hypoplasia_grade"
    """
    Structural grade of foveal hypoplasia on OCT (0 = normal, 1-4).
    """


class UnitEnum(str, Enum):
    """
    Units of measurement, bound to UO where a term exists.
    """
    logMAR = "logMAR"
    """
    Logarithm of the minimum angle of resolution. Local term: not in UO (see docs/decisions/0001-logmar-unit.md).
    """
    micrometer = "micrometre"
    dimensionless_unit = "grade"
    """
    Ordinal grade, recorded as a dimensionless value.
    """


class LateralityEnum(str, Enum):
    """
    Which eye a measurement refers to.
    """
    left = "left"
    right = "right"
    both = "both"


class SexEnum(str, Enum):
    """
    Sex recorded for the participant, bound to PATO.
    """
    female = "female"
    male = "male"
    unknown = "unknown"


class ZygosityEnum(str, Enum):
    """
    Zygosity of a genotype call, bound to GENO.
    """
    heterozygous = "heterozygous"
    homozygous = "homozygous"
    hemizygous = "hemizygous"


class GeneEnum(str, Enum):
    """
    Albinism genes, bound to HGNC.
    """
    TYR = "TYR"
    OCA2 = "OCA2"
    TYRP1 = "TYRP1"
    SLC45A2 = "SLC45A2"
    GPR143 = "GPR143"


class AcmgClassificationEnum(str, Enum):
    """
    ACMG/AMP 2015 five-tier variant classification.
    """
    pathogenic = "pathogenic"
    likely_pathogenic = "likely_pathogenic"
    uncertain_significance = "uncertain_significance"
    likely_benign = "likely_benign"
    benign = "benign"


class SourceTypeEnum(str, Enum):
    """
    Kind of source document a record was curated from.
    """
    clinic_letter = "clinic_letter"
    genetic_test_report = "genetic_test_report"
    imaging_report = "imaging_report"
    llm_proposal_reviewed = "llm_proposal_reviewed"
    """
    Proposed by an LLM from a free-text note, then reviewed by a curator.
    """


class EvidenceEnum(str, Enum):
    """
    Evidence type, bound to ECO.
    """
    physical_examination_evidence_used_in_manual_assertion = "physical_examination"
    imaging_assay_evidence_used_in_manual_assertion = "imaging"
    sequencing_assay_evidence_used_in_manual_assertion = "sequencing"
    author_statement_used_in_manual_assertion = "author_statement"
    curator_inference_used_in_manual_assertion = "curator_inference"



class Dataset(ConfiguredBaseModel):
    """
    Top-level container. Holds participants and the shared list of variants that genotype records point to.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema',
         'tree_root': True})

    id: str = Field(default=..., description="""Unique identifier (a CURIE) for the record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Participant', 'Variant', 'Visit'],
         'slot_uri': 'schema:identifier'} })
    title: Optional[str] = Field(default=None, description="""Human-readable title of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:title'} })
    schema_version: str = Field(default=..., description="""Version of this schema that the data were curated against.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset']} })
    participants: list[Participant] = Field(default=..., description="""Participants in the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset']} })
    variants: Optional[list[Variant]] = Field(default=None, description="""Shared list of variants; genotypes refer to these by ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset']} })

    @field_validator('schema_version')
    def pattern_schema_version(cls, v):
        pattern=re.compile(r"^\d+\.\d+\.\d+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid schema_version format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid schema_version format: {v}"
            raise ValueError(err_msg)
        return v


class CuratedRecord(ConfiguredBaseModel):
    """
    Abstract parent for every record that a curator asserts. Children inherit the required provenance slot, so provenance is defined once.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    provenance: Provenance = Field(default=..., description="""Provenance of this record (required on every curated record).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRecord'], 'slot_uri': 'prov:wasDerivedFrom'} })


class Provenance(ConfiguredBaseModel):
    """
    Who recorded a fact, when, from what source, and on what evidence.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    source_type: SourceTypeEnum = Field(default=..., description="""Type of source document.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Provenance']} })
    source_id: str = Field(default=..., description="""Identifier of the source document, e.g. a synthetic clinic letter ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Provenance']} })
    curator: str = Field(default=..., description="""Curator initials or ORCID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Provenance'], 'slot_uri': 'prov:wasAttributedTo'} })
    curation_date: date = Field(default=..., description="""Date the record was curated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Provenance'], 'slot_uri': 'prov:generatedAtTime'} })
    evidence: EvidenceEnum = Field(default=..., description="""Type of evidence supporting the assertion (ECO).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Provenance']} })
    curation_notes: Optional[str] = Field(default=None, description="""Free-text reasoning, e.g. why a term was chosen.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Provenance']} })


class Participant(CuratedRecord):
    """
    A synthetic study participant.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'schema:Patient',
         'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema',
         'slot_usage': {'id': {'name': 'id', 'pattern': '^albinism_schema:P\\d{3}$'}}})

    id: str = Field(default=..., description="""Unique identifier (a CURIE) for the record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Participant', 'Variant', 'Visit'],
         'slot_uri': 'schema:identifier'} })
    year_of_birth: int = Field(default=..., description="""Year of birth; full date of birth is not stored, to limit identifiability.""", ge=1900, le=2026, json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    sex: SexEnum = Field(default=..., description="""Recorded sex.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    diagnoses: Optional[list[Diagnosis]] = Field(default=None, description="""Diagnoses for the participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    phenotypic_features: Optional[list[PhenotypicFeature]] = Field(default=None, description="""Phenotypic features observed or excluded.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    genotypes: Optional[list[Genotype]] = Field(default=None, description="""Genotype calls for the participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    visits: Optional[list[Visit]] = Field(default=None, description="""Clinical visits.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    provenance: Provenance = Field(default=..., description="""Provenance of this record (required on every curated record).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRecord'], 'slot_uri': 'prov:wasDerivedFrom'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^albinism_schema:P\d{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class Diagnosis(CuratedRecord):
    """
    A clinical or molecular diagnosis of an albinism subtype.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    disease: AlbinismDiseaseEnum = Field(default=..., description="""Albinism subtype (MONDO).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Diagnosis']} })
    age_at_diagnosis: Optional[float] = Field(default=None, description="""Age in years at diagnosis.""", ge=0, le=120, json_schema_extra = { "linkml_meta": {'domain_of': ['Diagnosis']} })
    provenance: Provenance = Field(default=..., description="""Provenance of this record (required on every curated record).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRecord'], 'slot_uri': 'prov:wasDerivedFrom'} })


class PhenotypicFeature(CuratedRecord):
    """
    An HPO-coded feature observed in, or explicitly excluded from, a participant.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    phenotype: AlbinismPhenotypeEnum = Field(default=..., description="""The phenotypic feature (HPO).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypicFeature']} })
    excluded: Optional[bool] = Field(default=None, description="""True if the feature was looked for and is absent. Absent is different from not recorded.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypicFeature']} })
    anatomical_site: Optional[AnatomyEnum] = Field(default=None, description="""Anatomical site (UBERON).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypicFeature', 'Measurement']} })
    provenance: Provenance = Field(default=..., description="""Provenance of this record (required on every curated record).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRecord'], 'slot_uri': 'prov:wasDerivedFrom'} })


class Genotype(CuratedRecord):
    """
    One participant's call at one variant.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    variant: str = Field(default=..., description="""Reference (by ID) to a Variant in the dataset's variants list.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Genotype']} })
    zygosity: ZygosityEnum = Field(default=..., description="""Zygosity of the call (GENO).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Genotype']} })
    provenance: Provenance = Field(default=..., description="""Provenance of this record (required on every curated record).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRecord'], 'slot_uri': 'prov:wasDerivedFrom'} })


class Variant(CuratedRecord):
    """
    A sequence variant, defined once and referenced by genotype records.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema',
         'slot_usage': {'id': {'name': 'id', 'pattern': '^albinism_schema:VAR\\d{3}$'}}})

    id: str = Field(default=..., description="""Unique identifier (a CURIE) for the record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Participant', 'Variant', 'Visit'],
         'slot_uri': 'schema:identifier'} })
    gene: GeneEnum = Field(default=..., description="""Gene symbol (HGNC).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variant']} })
    transcript: str = Field(default=..., description="""RefSeq transcript, ideally MANE Select.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variant']} })
    hgvs_c: str = Field(default=..., description="""Coding DNA change in HGVS notation, relative to the transcript.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variant']} })
    hgvs_p: Optional[str] = Field(default=None, description="""Predicted protein change in HGVS notation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variant']} })
    acmg_classification: AcmgClassificationEnum = Field(default=..., description="""ACMG/AMP classification of the variant. Illustrative only in this synthetic dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variant']} })
    provenance: Provenance = Field(default=..., description="""Provenance of this record (required on every curated record).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRecord'], 'slot_uri': 'prov:wasDerivedFrom'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^albinism_schema:VAR\d{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('transcript')
    def pattern_transcript(cls, v):
        pattern=re.compile(r"^NM_\d+\.\d+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid transcript format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid transcript format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('hgvs_c')
    def pattern_hgvs_c(cls, v):
        pattern=re.compile(r"^c\.[0-9*_+\-]+([ACGT]>[ACGT]|del[ACGT]*|dup[ACGT]*|ins[ACGT]+|delins[ACGT]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid hgvs_c format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid hgvs_c format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('hgvs_p')
    def pattern_hgvs_p(cls, v):
        pattern=re.compile(r"^p\.(\(.*\)|[A-Z][a-z]{2}\d+([A-Z][a-z]{2}|Ter|fs.*|\*|=))$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid hgvs_p format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid hgvs_p format: {v}"
            raise ValueError(err_msg)
        return v


class Visit(CuratedRecord):
    """
    One clinical encounter. Measurements taken at the visit are grouped under it and share its provenance.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema',
         'slot_usage': {'id': {'name': 'id', 'pattern': '^albinism_schema:V\\d{3}$'}}})

    id: str = Field(default=..., description="""Unique identifier (a CURIE) for the record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Participant', 'Variant', 'Visit'],
         'slot_uri': 'schema:identifier'} })
    visit_date: date = Field(default=..., description="""Date of the visit.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Visit']} })
    age_at_visit: float = Field(default=..., description="""Age in years at the visit.""", ge=0, le=120, json_schema_extra = { "linkml_meta": {'domain_of': ['Visit']} })
    measurements: Optional[list[Measurement]] = Field(default=None, description="""Measurements taken at the visit (at least one).""", min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Visit']} })
    provenance: Provenance = Field(default=..., description="""Provenance of this record (required on every curated record).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRecord'], 'slot_uri': 'prov:wasDerivedFrom'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^albinism_schema:V\d{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class Measurement(ConfiguredBaseModel):
    """
    A single quantitative or graded result from a visit.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema',
         'rules': [{'description': 'Visual acuity must be in logMAR, between -0.3 and '
                                   '3.0.',
                    'postconditions': {'slot_conditions': {'unit': {'equals_string': 'logMAR',
                                                                    'name': 'unit'},
                                                           'value': {'maximum_value': 3.0,
                                                                     'minimum_value': -0.3,
                                                                     'name': 'value'}}},
                    'preconditions': {'slot_conditions': {'assay': {'equals_string': 'visual_acuity',
                                                                    'name': 'assay'}}}},
                   {'description': 'Foveal pit depth must be in micrometres, between 0 '
                                   'and 250.',
                    'postconditions': {'slot_conditions': {'unit': {'equals_string': 'micrometre',
                                                                    'name': 'unit'},
                                                           'value': {'maximum_value': 250,
                                                                     'minimum_value': 0,
                                                                     'name': 'value'}}},
                    'preconditions': {'slot_conditions': {'assay': {'equals_string': 'foveal_pit_depth',
                                                                    'name': 'assay'}}}},
                   {'description': 'Foveal hypoplasia grade must be a grade from 0 to '
                                   '4.',
                    'postconditions': {'slot_conditions': {'unit': {'equals_string': 'grade',
                                                                    'name': 'unit'},
                                                           'value': {'maximum_value': 4,
                                                                     'minimum_value': 0,
                                                                     'name': 'value'}}},
                    'preconditions': {'slot_conditions': {'assay': {'equals_string': 'foveal_hypoplasia_grade',
                                                                    'name': 'assay'}}}}]})

    assay: AssayEnum = Field(default=..., description="""What was measured.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    value: float = Field(default=..., description="""Numeric result.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    unit: UnitEnum = Field(default=..., description="""Unit of the value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    laterality: LateralityEnum = Field(default=..., description="""Eye the measurement refers to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    anatomical_site: Optional[AnatomyEnum] = Field(default=None, description="""Anatomical site (UBERON).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypicFeature', 'Measurement']} })
    method: Optional[str] = Field(default=None, description="""Instrument or test used, e.g. ETDRS chart, OCT.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Dataset.model_rebuild()
CuratedRecord.model_rebuild()
Provenance.model_rebuild()
Participant.model_rebuild()
Diagnosis.model_rebuild()
PhenotypicFeature.model_rebuild()
Genotype.model_rebuild()
Variant.model_rebuild()
Visit.model_rebuild()
Measurement.model_rebuild()
