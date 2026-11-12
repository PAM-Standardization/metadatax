from .__enums__ import Role, Accessibility

from .institution import Institution
from .person import Person
from .team import Team
from .tag import Tag

from .person_institution_relation import PersonInstitutionRelation
from .contact_relation import ContactRelation
from .tagged_item import TaggedItem

from .responsible_party import (
    ResponsibleParty,
    ResponsiblePartyParentRelation,
    ContactInfo,
    Address,
    OnlineResource,
    Telephone,
)
