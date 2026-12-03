# Auto generated from albinism_schema.yaml by pythongen.py version: 0.0.1
# Schema: albinism-schema
#
# id: https://w3id.org/davidjohngreen/albinism-schema
# description: A LinkML schema for harmonised albinism phenotype, biomarker and genotype data.
#   Diseases are bound to MONDO, phenotypes to HPO, anatomy to UBERON, units to UO,
#   zygosity to GENO, evidence to ECO and genes to HGNC. All example data are synthetic.
# license: Apache-2.0

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Date, Float, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE, XSDDate

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
ECO = CurieNamespace('ECO', 'http://purl.obolibrary.org/obo/ECO_')
GENO = CurieNamespace('GENO', 'http://purl.obolibrary.org/obo/GENO_')
HGNC = CurieNamespace('HGNC', 'http://identifiers.org/hgnc/')
HP = CurieNamespace('HP', 'http://purl.obolibrary.org/obo/HP_')
MONDO = CurieNamespace('MONDO', 'http://purl.obolibrary.org/obo/MONDO_')
PATO = CurieNamespace('PATO', 'http://purl.obolibrary.org/obo/PATO_')
UBERON = CurieNamespace('UBERON', 'http://purl.obolibrary.org/obo/UBERON_')
UO = CurieNamespace('UO', 'http://purl.obolibrary.org/obo/UO_')
ALBINISM_SCHEMA = CurieNamespace('albinism_schema', 'https://w3id.org/davidjohngreen/albinism-schema/')
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
PROV = CurieNamespace('prov', 'http://www.w3.org/ns/prov#')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
DEFAULT_ = ALBINISM_SCHEMA


# Types

# Class references
class DatasetId(URIorCURIE):
    pass


class ParticipantId(URIorCURIE):
    pass


class VariantId(URIorCURIE):
    pass


class VisitId(URIorCURIE):
    pass


@dataclass(repr=False)
class Dataset(YAMLRoot):
    """
    Top-level container. Holds participants and the shared list of variants that genotype records point to.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Dataset"]
    class_class_curie: ClassVar[str] = "albinism_schema:Dataset"
    class_name: ClassVar[str] = "Dataset"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Dataset

    id: Union[str, DatasetId] = None
    schema_version: str = None
    participants: Union[dict[Union[str, ParticipantId], Union[dict, "Participant"]], list[Union[dict, "Participant"]]] = empty_dict()
    title: Optional[str] = None
    variants: Optional[Union[dict[Union[str, VariantId], Union[dict, "Variant"]], list[Union[dict, "Variant"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DatasetId):
            self.id = DatasetId(self.id)

        if self._is_empty(self.schema_version):
            self.MissingRequiredField("schema_version")
        if not isinstance(self.schema_version, str):
            self.schema_version = str(self.schema_version)

        if self._is_empty(self.participants):
            self.MissingRequiredField("participants")
        self._normalize_inlined_as_list(slot_name="participants", slot_type=Participant, key_name="id", keyed=True)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        self._normalize_inlined_as_list(slot_name="variants", slot_type=Variant, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CuratedRecord(YAMLRoot):
    """
    Abstract parent for every record that a curator asserts. Children inherit the required provenance slot, so
    provenance is defined once.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["CuratedRecord"]
    class_class_curie: ClassVar[str] = "albinism_schema:CuratedRecord"
    class_name: ClassVar[str] = "CuratedRecord"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.CuratedRecord

    provenance: Union[dict, "Provenance"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.provenance):
            self.MissingRequiredField("provenance")
        if not isinstance(self.provenance, Provenance):
            self.provenance = Provenance(**as_dict(self.provenance))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Provenance(YAMLRoot):
    """
    Who recorded a fact, when, from what source, and on what evidence.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "Provenance"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Provenance

    source_type: Union[str, "SourceTypeEnum"] = None
    source_id: str = None
    curator: str = None
    curation_date: Union[str, XSDDate] = None
    evidence: Union[str, "EvidenceEnum"] = None
    curation_notes: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.source_type):
            self.MissingRequiredField("source_type")
        if not isinstance(self.source_type, SourceTypeEnum):
            self.source_type = SourceTypeEnum(self.source_type)

        if self._is_empty(self.source_id):
            self.MissingRequiredField("source_id")
        if not isinstance(self.source_id, str):
            self.source_id = str(self.source_id)

        if self._is_empty(self.curator):
            self.MissingRequiredField("curator")
        if not isinstance(self.curator, str):
            self.curator = str(self.curator)

        if self._is_empty(self.curation_date):
            self.MissingRequiredField("curation_date")
        if not isinstance(self.curation_date, XSDDate):
            self.curation_date = XSDDate(self.curation_date)

        if self._is_empty(self.evidence):
            self.MissingRequiredField("evidence")
        if not isinstance(self.evidence, EvidenceEnum):
            self.evidence = EvidenceEnum(self.evidence)

        if self.curation_notes is not None and not isinstance(self.curation_notes, str):
            self.curation_notes = str(self.curation_notes)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Participant(CuratedRecord):
    """
    A synthetic study participant.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SCHEMA["Patient"]
    class_class_curie: ClassVar[str] = "schema:Patient"
    class_name: ClassVar[str] = "Participant"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Participant

    id: Union[str, ParticipantId] = None
    provenance: Union[dict, Provenance] = None
    year_of_birth: int = None
    sex: Union[str, "SexEnum"] = None
    diagnoses: Optional[Union[Union[dict, "Diagnosis"], list[Union[dict, "Diagnosis"]]]] = empty_list()
    phenotypic_features: Optional[Union[Union[dict, "PhenotypicFeature"], list[Union[dict, "PhenotypicFeature"]]]] = empty_list()
    genotypes: Optional[Union[Union[dict, "Genotype"], list[Union[dict, "Genotype"]]]] = empty_list()
    visits: Optional[Union[dict[Union[str, VisitId], Union[dict, "Visit"]], list[Union[dict, "Visit"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ParticipantId):
            self.id = ParticipantId(self.id)

        if self._is_empty(self.year_of_birth):
            self.MissingRequiredField("year_of_birth")
        if not isinstance(self.year_of_birth, int):
            self.year_of_birth = int(self.year_of_birth)

        if self._is_empty(self.sex):
            self.MissingRequiredField("sex")
        if not isinstance(self.sex, SexEnum):
            self.sex = SexEnum(self.sex)

        self._normalize_inlined_as_list(slot_name="diagnoses", slot_type=Diagnosis, key_name="disease", keyed=False)

        self._normalize_inlined_as_list(slot_name="phenotypic_features", slot_type=PhenotypicFeature, key_name="phenotype", keyed=False)

        self._normalize_inlined_as_list(slot_name="genotypes", slot_type=Genotype, key_name="zygosity", keyed=False)

        self._normalize_inlined_as_list(slot_name="visits", slot_type=Visit, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Diagnosis(CuratedRecord):
    """
    A clinical or molecular diagnosis of an albinism subtype.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Diagnosis"]
    class_class_curie: ClassVar[str] = "albinism_schema:Diagnosis"
    class_name: ClassVar[str] = "Diagnosis"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Diagnosis

    provenance: Union[dict, Provenance] = None
    disease: Union[str, "AlbinismDiseaseEnum"] = None
    age_at_diagnosis: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.disease):
            self.MissingRequiredField("disease")
        if not isinstance(self.disease, AlbinismDiseaseEnum):
            self.disease = AlbinismDiseaseEnum(self.disease)

        if self.age_at_diagnosis is not None and not isinstance(self.age_at_diagnosis, float):
            self.age_at_diagnosis = float(self.age_at_diagnosis)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhenotypicFeature(CuratedRecord):
    """
    An HPO-coded feature observed in, or explicitly excluded from, a participant.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["PhenotypicFeature"]
    class_class_curie: ClassVar[str] = "albinism_schema:PhenotypicFeature"
    class_name: ClassVar[str] = "PhenotypicFeature"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.PhenotypicFeature

    provenance: Union[dict, Provenance] = None
    phenotype: Union[str, "AlbinismPhenotypeEnum"] = None
    excluded: Optional[Union[bool, Bool]] = None
    anatomical_site: Optional[Union[str, "AnatomyEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.phenotype):
            self.MissingRequiredField("phenotype")
        if not isinstance(self.phenotype, AlbinismPhenotypeEnum):
            self.phenotype = AlbinismPhenotypeEnum(self.phenotype)

        if self.excluded is not None and not isinstance(self.excluded, Bool):
            self.excluded = Bool(self.excluded)

        if self.anatomical_site is not None and not isinstance(self.anatomical_site, AnatomyEnum):
            self.anatomical_site = AnatomyEnum(self.anatomical_site)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Genotype(CuratedRecord):
    """
    One participant's call at one variant.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Genotype"]
    class_class_curie: ClassVar[str] = "albinism_schema:Genotype"
    class_name: ClassVar[str] = "Genotype"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Genotype

    provenance: Union[dict, Provenance] = None
    variant: Union[str, VariantId] = None
    zygosity: Union[str, "ZygosityEnum"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.variant):
            self.MissingRequiredField("variant")
        if not isinstance(self.variant, VariantId):
            self.variant = VariantId(self.variant)

        if self._is_empty(self.zygosity):
            self.MissingRequiredField("zygosity")
        if not isinstance(self.zygosity, ZygosityEnum):
            self.zygosity = ZygosityEnum(self.zygosity)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Variant(CuratedRecord):
    """
    A sequence variant, defined once and referenced by genotype records.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Variant"]
    class_class_curie: ClassVar[str] = "albinism_schema:Variant"
    class_name: ClassVar[str] = "Variant"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Variant

    id: Union[str, VariantId] = None
    provenance: Union[dict, Provenance] = None
    gene: Union[str, "GeneEnum"] = None
    transcript: str = None
    hgvs_c: str = None
    acmg_classification: Union[str, "AcmgClassificationEnum"] = None
    hgvs_p: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VariantId):
            self.id = VariantId(self.id)

        if self._is_empty(self.gene):
            self.MissingRequiredField("gene")
        if not isinstance(self.gene, GeneEnum):
            self.gene = GeneEnum(self.gene)

        if self._is_empty(self.transcript):
            self.MissingRequiredField("transcript")
        if not isinstance(self.transcript, str):
            self.transcript = str(self.transcript)

        if self._is_empty(self.hgvs_c):
            self.MissingRequiredField("hgvs_c")
        if not isinstance(self.hgvs_c, str):
            self.hgvs_c = str(self.hgvs_c)

        if self._is_empty(self.acmg_classification):
            self.MissingRequiredField("acmg_classification")
        if not isinstance(self.acmg_classification, AcmgClassificationEnum):
            self.acmg_classification = AcmgClassificationEnum(self.acmg_classification)

        if self.hgvs_p is not None and not isinstance(self.hgvs_p, str):
            self.hgvs_p = str(self.hgvs_p)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Visit(CuratedRecord):
    """
    One clinical encounter. Measurements taken at the visit are grouped under it and share its provenance.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Visit"]
    class_class_curie: ClassVar[str] = "albinism_schema:Visit"
    class_name: ClassVar[str] = "Visit"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Visit

    id: Union[str, VisitId] = None
    provenance: Union[dict, Provenance] = None
    visit_date: Union[str, XSDDate] = None
    age_at_visit: float = None
    measurements: Optional[Union[Union[dict, "Measurement"], list[Union[dict, "Measurement"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VisitId):
            self.id = VisitId(self.id)

        if self._is_empty(self.visit_date):
            self.MissingRequiredField("visit_date")
        if not isinstance(self.visit_date, XSDDate):
            self.visit_date = XSDDate(self.visit_date)

        if self._is_empty(self.age_at_visit):
            self.MissingRequiredField("age_at_visit")
        if not isinstance(self.age_at_visit, float):
            self.age_at_visit = float(self.age_at_visit)

        self._normalize_inlined_as_list(slot_name="measurements", slot_type=Measurement, key_name="assay", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Measurement(YAMLRoot):
    """
    A single quantitative or graded result from a visit.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Measurement"]
    class_class_curie: ClassVar[str] = "albinism_schema:Measurement"
    class_name: ClassVar[str] = "Measurement"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Measurement

    assay: Union[str, "AssayEnum"] = None
    value: float = None
    unit: Union[str, "UnitEnum"] = None
    laterality: Union[str, "LateralityEnum"] = None
    anatomical_site: Optional[Union[str, "AnatomyEnum"]] = None
    method: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.assay):
            self.MissingRequiredField("assay")
        if not isinstance(self.assay, AssayEnum):
            self.assay = AssayEnum(self.assay)

        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        if self._is_empty(self.unit):
            self.MissingRequiredField("unit")
        if not isinstance(self.unit, UnitEnum):
            self.unit = UnitEnum(self.unit)

        if self._is_empty(self.laterality):
            self.MissingRequiredField("laterality")
        if not isinstance(self.laterality, LateralityEnum):
            self.laterality = LateralityEnum(self.laterality)

        if self.anatomical_site is not None and not isinstance(self.anatomical_site, AnatomyEnum):
            self.anatomical_site = AnatomyEnum(self.anatomical_site)

        if self.method is not None and not isinstance(self.method, str):
            self.method = str(self.method)

        super().__post_init__(**kwargs)


# Enumerations
class AlbinismDiseaseEnum(EnumDefinitionImpl):
    """
    Albinism subtypes, bound to MONDO.
    """
    OCA1A = PermissibleValue(
        text="OCA1A",
        title="oculocutaneous albinism type 1A",
        meaning=MONDO["0008745"])
    OCA1B = PermissibleValue(
        text="OCA1B",
        title="oculocutaneous albinism type 1B",
        meaning=MONDO["0011749"])
    OCA2 = PermissibleValue(
        text="OCA2",
        title="oculocutaneous albinism type 2",
        meaning=MONDO["0008746"])
    OCA3 = PermissibleValue(
        text="OCA3",
        title="oculocutaneous albinism type 3",
        meaning=MONDO["0008747"])
    OCA4 = PermissibleValue(
        text="OCA4",
        title="oculocutaneous albinism type 4",
        meaning=MONDO["0011683"])
    OA1 = PermissibleValue(
        text="OA1",
        title="X-linked recessive ocular albinism",
        meaning=MONDO["0021019"])
    OCA_unspecified = PermissibleValue(
        text="OCA_unspecified",
        title="oculocutaneous albinism",
        description="Use when the subtype is not known (broader term).",
        meaning=MONDO["0018910"])

    _defn = EnumDefinition(
        name="AlbinismDiseaseEnum",
        description="Albinism subtypes, bound to MONDO.",
    )

class AlbinismPhenotypeEnum(EnumDefinitionImpl):
    """
    Curated subset of HPO terms used in albinism. All must sit under Phenotypic abnormality (HP:0000118); see
    EyePhenotypeDynamicEnum.
    """
    foveal_hypoplasia = PermissibleValue(
        text="foveal_hypoplasia",
        title="Hypoplasia of the fovea",
        meaning=HP["0007750"])
    nystagmus = PermissibleValue(
        text="nystagmus",
        title="Nystagmus",
        meaning=HP["0000639"])
    iris_transillumination_defect = PermissibleValue(
        text="iris_transillumination_defect",
        title="Iris transillumination defect",
        meaning=HP["0012805"])
    fundus_hypopigmentation = PermissibleValue(
        text="fundus_hypopigmentation",
        title="Fundus hypopigmentation",
        meaning=HP["0007894"])
    reduced_visual_acuity = PermissibleValue(
        text="reduced_visual_acuity",
        title="Reduced visual acuity",
        meaning=HP["0007663"])
    strabismus = PermissibleValue(
        text="strabismus",
        title="Strabismus",
        meaning=HP["0000486"])
    photophobia = PermissibleValue(
        text="photophobia",
        title="Photophobia",
        meaning=HP["0000613"])
    optic_nerve_misrouting = PermissibleValue(
        text="optic_nerve_misrouting",
        title="Optic nerve misrouting",
        meaning=HP["0025551"])
    skin_hypopigmentation = PermissibleValue(
        text="skin_hypopigmentation",
        title="Hypopigmentation of the skin",
        meaning=HP["0001010"])
    hair_hypopigmentation = PermissibleValue(
        text="hair_hypopigmentation",
        title="Hypopigmentation of hair",
        meaning=HP["0005599"])

    _defn = EnumDefinition(
        name="AlbinismPhenotypeEnum",
        description="""Curated subset of HPO terms used in albinism. All must sit under Phenotypic abnormality (HP:0000118); see EyePhenotypeDynamicEnum.""",
    )

class EyePhenotypeDynamicEnum(EnumDefinitionImpl):
    """
    Dynamic enum: any descendant of Abnormality of the eye. Not used as a range yet, because linkml-validate cannot
    expand it without an ontology backend; scripts/check_terms.py enforces the same rule for the static enum.
    """
    _defn = EnumDefinition(
        name="EyePhenotypeDynamicEnum",
        description="""Dynamic enum: any descendant of Abnormality of the eye. Not used as a range yet, because linkml-validate cannot expand it without an ontology backend; scripts/check_terms.py enforces the same rule for the static enum.""",
    )

class AnatomyEnum(EnumDefinitionImpl):
    """
    Anatomical sites, bound to UBERON.
    """
    fovea_centralis = PermissibleValue(
        text="fovea_centralis",
        meaning=UBERON["0001786"])
    macula_lutea = PermissibleValue(
        text="macula_lutea",
        meaning=UBERON["0000053"])
    retina = PermissibleValue(
        text="retina",
        meaning=UBERON["0000966"])
    iris = PermissibleValue(
        text="iris",
        meaning=UBERON["0001769"])
    eye = PermissibleValue(
        text="eye",
        meaning=UBERON["0000970"])
    optic_chiasma = PermissibleValue(
        text="optic_chiasma",
        meaning=UBERON["0000959"])
    skin_of_body = PermissibleValue(
        text="skin_of_body",
        meaning=UBERON["0002097"])
    hair = PermissibleValue(
        text="hair",
        title="strand of hair",
        meaning=UBERON["0001037"])

    _defn = EnumDefinition(
        name="AnatomyEnum",
        description="Anatomical sites, bound to UBERON.",
    )

class AssayEnum(EnumDefinitionImpl):
    """
    Assays measured. Local terms: no suitable assay term was found in the ontologies checked (see
    docs/decisions/0002-assay-terms.md).
    """
    visual_acuity = PermissibleValue(
        text="visual_acuity",
        description="Best-corrected distance visual acuity.")
    foveal_pit_depth = PermissibleValue(
        text="foveal_pit_depth",
        description="Depth of the foveal pit measured on OCT.")
    foveal_hypoplasia_grade = PermissibleValue(
        text="foveal_hypoplasia_grade",
        description="Structural grade of foveal hypoplasia on OCT (0 = normal, 1-4).")

    _defn = EnumDefinition(
        name="AssayEnum",
        description="""Assays measured. Local terms: no suitable assay term was found in the ontologies checked (see docs/decisions/0002-assay-terms.md).""",
    )

class UnitEnum(EnumDefinitionImpl):
    """
    Units of measurement, bound to UO where a term exists.
    """
    logMAR = PermissibleValue(
        text="logMAR",
        description="""Logarithm of the minimum angle of resolution. Local term: not in UO (see docs/decisions/0001-logmar-unit.md).""")
    micrometre = PermissibleValue(
        text="micrometre",
        title="micrometer",
        meaning=UO["0000017"])
    grade = PermissibleValue(
        text="grade",
        title="dimensionless unit",
        description="Ordinal grade, recorded as a dimensionless value.",
        meaning=UO["0000186"])

    _defn = EnumDefinition(
        name="UnitEnum",
        description="Units of measurement, bound to UO where a term exists.",
    )

class LateralityEnum(EnumDefinitionImpl):
    """
    Which eye a measurement refers to.
    """
    left = PermissibleValue(text="left")
    right = PermissibleValue(text="right")
    both = PermissibleValue(text="both")

    _defn = EnumDefinition(
        name="LateralityEnum",
        description="Which eye a measurement refers to.",
    )

class SexEnum(EnumDefinitionImpl):
    """
    Sex recorded for the participant, bound to PATO.
    """
    female = PermissibleValue(
        text="female",
        meaning=PATO["0000383"])
    male = PermissibleValue(
        text="male",
        meaning=PATO["0000384"])
    unknown = PermissibleValue(text="unknown")

    _defn = EnumDefinition(
        name="SexEnum",
        description="Sex recorded for the participant, bound to PATO.",
    )

class ZygosityEnum(EnumDefinitionImpl):
    """
    Zygosity of a genotype call, bound to GENO.
    """
    heterozygous = PermissibleValue(
        text="heterozygous",
        meaning=GENO["0000135"])
    homozygous = PermissibleValue(
        text="homozygous",
        meaning=GENO["0000136"])
    hemizygous = PermissibleValue(
        text="hemizygous",
        meaning=GENO["0000134"])

    _defn = EnumDefinition(
        name="ZygosityEnum",
        description="Zygosity of a genotype call, bound to GENO.",
    )

class GeneEnum(EnumDefinitionImpl):
    """
    Albinism genes, bound to HGNC.
    """
    TYR = PermissibleValue(
        text="TYR",
        meaning=HGNC["12442"])
    OCA2 = PermissibleValue(
        text="OCA2",
        meaning=HGNC["8101"])
    TYRP1 = PermissibleValue(
        text="TYRP1",
        meaning=HGNC["12450"])
    SLC45A2 = PermissibleValue(
        text="SLC45A2",
        meaning=HGNC["16472"])
    GPR143 = PermissibleValue(
        text="GPR143",
        meaning=HGNC["20145"])

    _defn = EnumDefinition(
        name="GeneEnum",
        description="Albinism genes, bound to HGNC.",
    )

class AcmgClassificationEnum(EnumDefinitionImpl):
    """
    ACMG/AMP 2015 five-tier variant classification.
    """
    pathogenic = PermissibleValue(text="pathogenic")
    likely_pathogenic = PermissibleValue(text="likely_pathogenic")
    uncertain_significance = PermissibleValue(text="uncertain_significance")
    likely_benign = PermissibleValue(text="likely_benign")
    benign = PermissibleValue(text="benign")

    _defn = EnumDefinition(
        name="AcmgClassificationEnum",
        description="ACMG/AMP 2015 five-tier variant classification.",
    )

class SourceTypeEnum(EnumDefinitionImpl):
    """
    Kind of source document a record was curated from.
    """
    clinic_letter = PermissibleValue(text="clinic_letter")
    genetic_test_report = PermissibleValue(text="genetic_test_report")
    imaging_report = PermissibleValue(text="imaging_report")
    llm_proposal_reviewed = PermissibleValue(
        text="llm_proposal_reviewed",
        description="Proposed by an LLM from a free-text note, then reviewed by a curator.")

    _defn = EnumDefinition(
        name="SourceTypeEnum",
        description="Kind of source document a record was curated from.",
    )

class EvidenceEnum(EnumDefinitionImpl):
    """
    Evidence type, bound to ECO.
    """
    physical_examination = PermissibleValue(
        text="physical_examination",
        title="physical examination evidence used in manual assertion",
        meaning=ECO["0001246"])
    imaging = PermissibleValue(
        text="imaging",
        title="imaging assay evidence used in manual assertion",
        meaning=ECO["0001256"])
    sequencing = PermissibleValue(
        text="sequencing",
        title="sequencing assay evidence used in manual assertion",
        meaning=ECO["0007732"])
    author_statement = PermissibleValue(
        text="author_statement",
        title="author statement used in manual assertion",
        meaning=ECO["0000302"])
    curator_inference = PermissibleValue(
        text="curator_inference",
        title="curator inference used in manual assertion",
        meaning=ECO["0000305"])

    _defn = EnumDefinition(
        name="EvidenceEnum",
        description="Evidence type, bound to ECO.",
    )

# Slots
class slots:
    pass

slots.id = Slot(uri=SCHEMA.identifier, name="id", curie=SCHEMA.curie('identifier'),
                   model_uri=ALBINISM_SCHEMA.id, domain=None, range=URIRef)

slots.title = Slot(uri=DCTERMS.title, name="title", curie=DCTERMS.curie('title'),
                   model_uri=ALBINISM_SCHEMA.title, domain=None, range=Optional[str])

slots.schema_version = Slot(uri=ALBINISM_SCHEMA.schema_version, name="schema_version", curie=ALBINISM_SCHEMA.curie('schema_version'),
                   model_uri=ALBINISM_SCHEMA.schema_version, domain=None, range=str,
                   pattern=re.compile(r'^\d+\.\d+\.\d+$'))

slots.participants = Slot(uri=ALBINISM_SCHEMA.participants, name="participants", curie=ALBINISM_SCHEMA.curie('participants'),
                   model_uri=ALBINISM_SCHEMA.participants, domain=None, range=Union[dict[Union[str, ParticipantId], Union[dict, Participant]], list[Union[dict, Participant]]])

slots.variants = Slot(uri=ALBINISM_SCHEMA.variants, name="variants", curie=ALBINISM_SCHEMA.curie('variants'),
                   model_uri=ALBINISM_SCHEMA.variants, domain=None, range=Optional[Union[dict[Union[str, VariantId], Union[dict, Variant]], list[Union[dict, Variant]]]])

slots.provenance = Slot(uri=PROV.wasDerivedFrom, name="provenance", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=ALBINISM_SCHEMA.provenance, domain=None, range=Union[dict, Provenance])

slots.source_type = Slot(uri=ALBINISM_SCHEMA.source_type, name="source_type", curie=ALBINISM_SCHEMA.curie('source_type'),
                   model_uri=ALBINISM_SCHEMA.source_type, domain=None, range=Union[str, "SourceTypeEnum"])

slots.source_id = Slot(uri=ALBINISM_SCHEMA.source_id, name="source_id", curie=ALBINISM_SCHEMA.curie('source_id'),
                   model_uri=ALBINISM_SCHEMA.source_id, domain=None, range=str)

slots.curator = Slot(uri=PROV.wasAttributedTo, name="curator", curie=PROV.curie('wasAttributedTo'),
                   model_uri=ALBINISM_SCHEMA.curator, domain=None, range=str)

slots.curation_date = Slot(uri=PROV.generatedAtTime, name="curation_date", curie=PROV.curie('generatedAtTime'),
                   model_uri=ALBINISM_SCHEMA.curation_date, domain=None, range=Union[str, XSDDate])

slots.evidence = Slot(uri=ALBINISM_SCHEMA.evidence, name="evidence", curie=ALBINISM_SCHEMA.curie('evidence'),
                   model_uri=ALBINISM_SCHEMA.evidence, domain=None, range=Union[str, "EvidenceEnum"])

slots.curation_notes = Slot(uri=ALBINISM_SCHEMA.curation_notes, name="curation_notes", curie=ALBINISM_SCHEMA.curie('curation_notes'),
                   model_uri=ALBINISM_SCHEMA.curation_notes, domain=None, range=Optional[str])

slots.year_of_birth = Slot(uri=ALBINISM_SCHEMA.year_of_birth, name="year_of_birth", curie=ALBINISM_SCHEMA.curie('year_of_birth'),
                   model_uri=ALBINISM_SCHEMA.year_of_birth, domain=None, range=int)

slots.sex = Slot(uri=ALBINISM_SCHEMA.sex, name="sex", curie=ALBINISM_SCHEMA.curie('sex'),
                   model_uri=ALBINISM_SCHEMA.sex, domain=None, range=Union[str, "SexEnum"])

slots.diagnoses = Slot(uri=ALBINISM_SCHEMA.diagnoses, name="diagnoses", curie=ALBINISM_SCHEMA.curie('diagnoses'),
                   model_uri=ALBINISM_SCHEMA.diagnoses, domain=None, range=Optional[Union[Union[dict, Diagnosis], list[Union[dict, Diagnosis]]]])

slots.phenotypic_features = Slot(uri=ALBINISM_SCHEMA.phenotypic_features, name="phenotypic_features", curie=ALBINISM_SCHEMA.curie('phenotypic_features'),
                   model_uri=ALBINISM_SCHEMA.phenotypic_features, domain=None, range=Optional[Union[Union[dict, PhenotypicFeature], list[Union[dict, PhenotypicFeature]]]])

slots.genotypes = Slot(uri=ALBINISM_SCHEMA.genotypes, name="genotypes", curie=ALBINISM_SCHEMA.curie('genotypes'),
                   model_uri=ALBINISM_SCHEMA.genotypes, domain=None, range=Optional[Union[Union[dict, Genotype], list[Union[dict, Genotype]]]])

slots.visits = Slot(uri=ALBINISM_SCHEMA.visits, name="visits", curie=ALBINISM_SCHEMA.curie('visits'),
                   model_uri=ALBINISM_SCHEMA.visits, domain=None, range=Optional[Union[dict[Union[str, VisitId], Union[dict, Visit]], list[Union[dict, Visit]]]])

slots.disease = Slot(uri=ALBINISM_SCHEMA.disease, name="disease", curie=ALBINISM_SCHEMA.curie('disease'),
                   model_uri=ALBINISM_SCHEMA.disease, domain=None, range=Union[str, "AlbinismDiseaseEnum"])

slots.age_at_diagnosis = Slot(uri=ALBINISM_SCHEMA.age_at_diagnosis, name="age_at_diagnosis", curie=ALBINISM_SCHEMA.curie('age_at_diagnosis'),
                   model_uri=ALBINISM_SCHEMA.age_at_diagnosis, domain=None, range=Optional[float])

slots.phenotype = Slot(uri=ALBINISM_SCHEMA.phenotype, name="phenotype", curie=ALBINISM_SCHEMA.curie('phenotype'),
                   model_uri=ALBINISM_SCHEMA.phenotype, domain=None, range=Union[str, "AlbinismPhenotypeEnum"])

slots.excluded = Slot(uri=ALBINISM_SCHEMA.excluded, name="excluded", curie=ALBINISM_SCHEMA.curie('excluded'),
                   model_uri=ALBINISM_SCHEMA.excluded, domain=None, range=Optional[Union[bool, Bool]])

slots.anatomical_site = Slot(uri=ALBINISM_SCHEMA.anatomical_site, name="anatomical_site", curie=ALBINISM_SCHEMA.curie('anatomical_site'),
                   model_uri=ALBINISM_SCHEMA.anatomical_site, domain=None, range=Optional[Union[str, "AnatomyEnum"]])

slots.variant = Slot(uri=ALBINISM_SCHEMA.variant, name="variant", curie=ALBINISM_SCHEMA.curie('variant'),
                   model_uri=ALBINISM_SCHEMA.variant, domain=None, range=Union[str, VariantId])

slots.zygosity = Slot(uri=ALBINISM_SCHEMA.zygosity, name="zygosity", curie=ALBINISM_SCHEMA.curie('zygosity'),
                   model_uri=ALBINISM_SCHEMA.zygosity, domain=None, range=Union[str, "ZygosityEnum"])

slots.gene = Slot(uri=ALBINISM_SCHEMA.gene, name="gene", curie=ALBINISM_SCHEMA.curie('gene'),
                   model_uri=ALBINISM_SCHEMA.gene, domain=None, range=Union[str, "GeneEnum"])

slots.transcript = Slot(uri=ALBINISM_SCHEMA.transcript, name="transcript", curie=ALBINISM_SCHEMA.curie('transcript'),
                   model_uri=ALBINISM_SCHEMA.transcript, domain=None, range=str,
                   pattern=re.compile(r'^NM_\d+\.\d+$'))

slots.hgvs_c = Slot(uri=ALBINISM_SCHEMA.hgvs_c, name="hgvs_c", curie=ALBINISM_SCHEMA.curie('hgvs_c'),
                   model_uri=ALBINISM_SCHEMA.hgvs_c, domain=None, range=str,
                   pattern=re.compile(r'^c\.[0-9*_+\-]+([ACGT]>[ACGT]|del[ACGT]*|dup[ACGT]*|ins[ACGT]+|delins[ACGT]+)$'))

slots.hgvs_p = Slot(uri=ALBINISM_SCHEMA.hgvs_p, name="hgvs_p", curie=ALBINISM_SCHEMA.curie('hgvs_p'),
                   model_uri=ALBINISM_SCHEMA.hgvs_p, domain=None, range=Optional[str],
                   pattern=re.compile(r'^p\.(\(.*\)|[A-Z][a-z]{2}\d+([A-Z][a-z]{2}|Ter|fs.*|\*|=))$'))

slots.acmg_classification = Slot(uri=ALBINISM_SCHEMA.acmg_classification, name="acmg_classification", curie=ALBINISM_SCHEMA.curie('acmg_classification'),
                   model_uri=ALBINISM_SCHEMA.acmg_classification, domain=None, range=Union[str, "AcmgClassificationEnum"])

slots.visit_date = Slot(uri=ALBINISM_SCHEMA.visit_date, name="visit_date", curie=ALBINISM_SCHEMA.curie('visit_date'),
                   model_uri=ALBINISM_SCHEMA.visit_date, domain=None, range=Union[str, XSDDate])

slots.age_at_visit = Slot(uri=ALBINISM_SCHEMA.age_at_visit, name="age_at_visit", curie=ALBINISM_SCHEMA.curie('age_at_visit'),
                   model_uri=ALBINISM_SCHEMA.age_at_visit, domain=None, range=float)

slots.measurements = Slot(uri=ALBINISM_SCHEMA.measurements, name="measurements", curie=ALBINISM_SCHEMA.curie('measurements'),
                   model_uri=ALBINISM_SCHEMA.measurements, domain=None, range=Optional[Union[Union[dict, Measurement], list[Union[dict, Measurement]]]])

slots.assay = Slot(uri=ALBINISM_SCHEMA.assay, name="assay", curie=ALBINISM_SCHEMA.curie('assay'),
                   model_uri=ALBINISM_SCHEMA.assay, domain=None, range=Union[str, "AssayEnum"])

slots.value = Slot(uri=ALBINISM_SCHEMA.value, name="value", curie=ALBINISM_SCHEMA.curie('value'),
                   model_uri=ALBINISM_SCHEMA.value, domain=None, range=float)

slots.unit = Slot(uri=ALBINISM_SCHEMA.unit, name="unit", curie=ALBINISM_SCHEMA.curie('unit'),
                   model_uri=ALBINISM_SCHEMA.unit, domain=None, range=Union[str, "UnitEnum"])

slots.laterality = Slot(uri=ALBINISM_SCHEMA.laterality, name="laterality", curie=ALBINISM_SCHEMA.curie('laterality'),
                   model_uri=ALBINISM_SCHEMA.laterality, domain=None, range=Union[str, "LateralityEnum"])

slots.method = Slot(uri=ALBINISM_SCHEMA.method, name="method", curie=ALBINISM_SCHEMA.curie('method'),
                   model_uri=ALBINISM_SCHEMA.method, domain=None, range=Optional[str])

slots.Participant_id = Slot(uri=SCHEMA.identifier, name="Participant_id", curie=SCHEMA.curie('identifier'),
                   model_uri=ALBINISM_SCHEMA.Participant_id, domain=Participant, range=Union[str, ParticipantId],
                   pattern=re.compile(r'^albinism_schema:P\d{3}$'))

slots.Variant_id = Slot(uri=SCHEMA.identifier, name="Variant_id", curie=SCHEMA.curie('identifier'),
                   model_uri=ALBINISM_SCHEMA.Variant_id, domain=Variant, range=Union[str, VariantId],
                   pattern=re.compile(r'^albinism_schema:VAR\d{3}$'))

slots.Visit_id = Slot(uri=SCHEMA.identifier, name="Visit_id", curie=SCHEMA.curie('identifier'),
                   model_uri=ALBINISM_SCHEMA.Visit_id, domain=Visit, range=Union[str, VisitId],
                   pattern=re.compile(r'^albinism_schema:V\d{3}$'))
