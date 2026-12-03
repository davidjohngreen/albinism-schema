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
version = "None"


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
     'description': 'Albinism phenotype and biomarker model (synthetic data only).',
     'id': 'https://w3id.org/davidjohngreen/albinism-schema',
     'imports': ['linkml:types'],
     'license': 'Apache-2.0',
     'name': 'albinism-schema',
     'prefixes': {'albinism_schema': {'prefix_prefix': 'albinism_schema',
                                      'prefix_reference': 'https://w3id.org/davidjohngreen/albinism-schema/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'}},
     'see_also': ['https://davidjohngreen.github.io/albinism-schema'],
     'source_file': 'src/albinism_schema/schema/albinism_schema.yaml',
     'title': 'albinism-schema'} )


class Dataset(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema',
         'tree_root': True})

    participants: Optional[list[Participant]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset']} })


class Participant(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Participant', 'Visit']} })
    year_of_birth: Optional[int] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    sex: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })
    visits: Optional[list[Visit]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Participant']} })


class Visit(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Participant', 'Visit']} })
    visit_date: Optional[date] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Visit']} })
    age_at_visit: Optional[float] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Visit']} })
    measurements: Optional[list[Measurement]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Visit']} })


class Measurement(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/davidjohngreen/albinism-schema'})

    assay: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    value: Optional[float] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    unit: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    method: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Dataset.model_rebuild()
Participant.model_rebuild()
Visit.model_rebuild()
Measurement.model_rebuild()
