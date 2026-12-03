# Auto generated from albinism_schema.yaml by pythongen.py version: 0.0.1
# Schema: albinism-schema
#
# id: https://w3id.org/davidjohngreen/albinism-schema
# description: Albinism phenotype and biomarker model (synthetic data only).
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

from linkml_runtime.linkml_model.types import Date, Float, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE, XSDDate

metamodel_version = "1.12.0"
version = None

# Namespaces
ALBINISM_SCHEMA = CurieNamespace('albinism_schema', 'https://w3id.org/davidjohngreen/albinism-schema/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
DEFAULT_ = ALBINISM_SCHEMA


# Types

# Class references
class ParticipantId(URIorCURIE):
    pass


class VisitId(URIorCURIE):
    pass


@dataclass(repr=False)
class Dataset(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Dataset"]
    class_class_curie: ClassVar[str] = "albinism_schema:Dataset"
    class_name: ClassVar[str] = "Dataset"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Dataset

    participants: Optional[Union[dict[Union[str, ParticipantId], Union[dict, "Participant"]], list[Union[dict, "Participant"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="participants", slot_type=Participant, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Participant(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Participant"]
    class_class_curie: ClassVar[str] = "albinism_schema:Participant"
    class_name: ClassVar[str] = "Participant"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Participant

    id: Union[str, ParticipantId] = None
    year_of_birth: Optional[int] = None
    sex: Optional[str] = None
    visits: Optional[Union[dict[Union[str, VisitId], Union[dict, "Visit"]], list[Union[dict, "Visit"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ParticipantId):
            self.id = ParticipantId(self.id)

        if self.year_of_birth is not None and not isinstance(self.year_of_birth, int):
            self.year_of_birth = int(self.year_of_birth)

        if self.sex is not None and not isinstance(self.sex, str):
            self.sex = str(self.sex)

        self._normalize_inlined_as_list(slot_name="visits", slot_type=Visit, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Visit(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Visit"]
    class_class_curie: ClassVar[str] = "albinism_schema:Visit"
    class_name: ClassVar[str] = "Visit"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Visit

    id: Union[str, VisitId] = None
    visit_date: Optional[Union[str, XSDDate]] = None
    age_at_visit: Optional[float] = None
    measurements: Optional[Union[Union[dict, "Measurement"], list[Union[dict, "Measurement"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VisitId):
            self.id = VisitId(self.id)

        if self.visit_date is not None and not isinstance(self.visit_date, XSDDate):
            self.visit_date = XSDDate(self.visit_date)

        if self.age_at_visit is not None and not isinstance(self.age_at_visit, float):
            self.age_at_visit = float(self.age_at_visit)

        if not isinstance(self.measurements, list):
            self.measurements = [self.measurements] if self.measurements is not None else []
        self.measurements = [v if isinstance(v, Measurement) else Measurement(**as_dict(v)) for v in self.measurements]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Measurement(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ALBINISM_SCHEMA["Measurement"]
    class_class_curie: ClassVar[str] = "albinism_schema:Measurement"
    class_name: ClassVar[str] = "Measurement"
    class_model_uri: ClassVar[URIRef] = ALBINISM_SCHEMA.Measurement

    assay: Optional[str] = None
    value: Optional[float] = None
    unit: Optional[str] = None
    method: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.assay is not None and not isinstance(self.assay, str):
            self.assay = str(self.assay)

        if self.value is not None and not isinstance(self.value, float):
            self.value = float(self.value)

        if self.unit is not None and not isinstance(self.unit, str):
            self.unit = str(self.unit)

        if self.method is not None and not isinstance(self.method, str):
            self.method = str(self.method)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.id = Slot(uri=ALBINISM_SCHEMA.id, name="id", curie=ALBINISM_SCHEMA.curie('id'),
                   model_uri=ALBINISM_SCHEMA.id, domain=None, range=URIRef)

slots.participants = Slot(uri=ALBINISM_SCHEMA.participants, name="participants", curie=ALBINISM_SCHEMA.curie('participants'),
                   model_uri=ALBINISM_SCHEMA.participants, domain=None, range=Optional[Union[dict[Union[str, ParticipantId], Union[dict, Participant]], list[Union[dict, Participant]]]])

slots.year_of_birth = Slot(uri=ALBINISM_SCHEMA.year_of_birth, name="year_of_birth", curie=ALBINISM_SCHEMA.curie('year_of_birth'),
                   model_uri=ALBINISM_SCHEMA.year_of_birth, domain=None, range=Optional[int])

slots.sex = Slot(uri=ALBINISM_SCHEMA.sex, name="sex", curie=ALBINISM_SCHEMA.curie('sex'),
                   model_uri=ALBINISM_SCHEMA.sex, domain=None, range=Optional[str])

slots.visits = Slot(uri=ALBINISM_SCHEMA.visits, name="visits", curie=ALBINISM_SCHEMA.curie('visits'),
                   model_uri=ALBINISM_SCHEMA.visits, domain=None, range=Optional[Union[dict[Union[str, VisitId], Union[dict, Visit]], list[Union[dict, Visit]]]])

slots.visit_date = Slot(uri=ALBINISM_SCHEMA.visit_date, name="visit_date", curie=ALBINISM_SCHEMA.curie('visit_date'),
                   model_uri=ALBINISM_SCHEMA.visit_date, domain=None, range=Optional[Union[str, XSDDate]])

slots.age_at_visit = Slot(uri=ALBINISM_SCHEMA.age_at_visit, name="age_at_visit", curie=ALBINISM_SCHEMA.curie('age_at_visit'),
                   model_uri=ALBINISM_SCHEMA.age_at_visit, domain=None, range=Optional[float])

slots.measurements = Slot(uri=ALBINISM_SCHEMA.measurements, name="measurements", curie=ALBINISM_SCHEMA.curie('measurements'),
                   model_uri=ALBINISM_SCHEMA.measurements, domain=None, range=Optional[Union[Union[dict, Measurement], list[Union[dict, Measurement]]]])

slots.value = Slot(uri=ALBINISM_SCHEMA.value, name="value", curie=ALBINISM_SCHEMA.curie('value'),
                   model_uri=ALBINISM_SCHEMA.value, domain=None, range=Optional[float])

slots.assay = Slot(uri=ALBINISM_SCHEMA.assay, name="assay", curie=ALBINISM_SCHEMA.curie('assay'),
                   model_uri=ALBINISM_SCHEMA.assay, domain=None, range=Optional[str])

slots.unit = Slot(uri=ALBINISM_SCHEMA.unit, name="unit", curie=ALBINISM_SCHEMA.curie('unit'),
                   model_uri=ALBINISM_SCHEMA.unit, domain=None, range=Optional[str])

slots.method = Slot(uri=ALBINISM_SCHEMA.method, name="method", curie=ALBINISM_SCHEMA.curie('method'),
                   model_uri=ALBINISM_SCHEMA.method, domain=None, range=Optional[str])
