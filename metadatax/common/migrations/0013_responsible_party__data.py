from django.contrib.contenttypes.models import ContentType
from django.db import migrations


# noinspection pep8-naming,unused-parameter
def migrate_common(apps, schema_editor):
    Person = apps.get_model("common", "Person")
    Institution = apps.get_model("common", "Institution")
    Organisation = apps.get_model("common", "Organisation")
    Contact = apps.get_model("common", "Contact")
    OnlineResource = apps.get_model("common", "OnlineResource")
    Address = apps.get_model("common", "Address")
    Individual = apps.get_model("common", "Individual")
    IndividualOrganisationRelation = apps.get_model("common", "IndividualOrganisationRelation")
    ContactRelation = apps.get_model("common", "ContactRelation")
    Responsibility = apps.get_model("common", "Responsibility")

    # Institution
    for institution in Institution.objects.all():
        party = Organisation.objects.create(
            name=institution.name,
            institution=institution,
        )
        if institution.city or institution.country or institution.mail or institution.website:
            contact_info = Contact.objects.create()
            if institution.website:
                OnlineResource.objects.create(
                    linkage=institution.website,
                    contact=contact_info
                )
            if institution.city or institution.country or institution.mail:
                address = Address.objects.create(
                    city=institution.city,
                    country=institution.country,
                    contact=contact_info
                )
                if institution.mail:
                    address.electronic_mail_address = [institution.mail]
                    address.save()
            party.contact_info.add(contact_info)

    # Person
    for person in Person.objects.all():
        party = Individual.objects.create(
            firstname=person.first_name,
            lastname=person.last_name,
            person=person
        )
        if person.mail or person.website:
            contact_info = Contact.objects.create()
            party.contact_info.add(contact_info)
            if person.website:
                OnlineResource.objects.create(
                    linkage=person.website,
                    contact=contact_info
                )
            if person.mail:
                Address.objects.create(
                    electronic_mail_address=[person.mail],
                    contact=contact_info
                )

        for rel in person.institution_relations.all():
            IndividualOrganisationRelation.objects.create(
                individual=party,
                organisation=Organisation.objects.get(institution_id=rel.institution_id),
                from_date=rel.from_date,
                to_date=rel.to_date,
                team_name=rel.team.name if rel.team else None
            )

    # ContactRelation
    for rel in ContactRelation.objects.all():
        def get_new_role(old_role: str) -> str:
            if old_role == "MC" or old_role == "CP":  # Main Contact or Contact Point
                return 'PC'  # Point of contact
            if old_role == "F":  # Funder
                return "Funder"
            if old_role == "PO":  # Project Owner
                return "Owner"
            if old_role == "PM":  # Project Manager
                return "PI"  # Principal Investigator
            if old_role == "DS":  # Dataset Supplier
                return "RP"  # Resource provider
            if old_role == "DP":  # Dataset Producer
                return 'Origin'  # Originator
            if old_role == "PD":  # Production Database
                return 'Custodian'
            return old_role

        if rel.contact_type.model == 'institution':
            Responsibility.objects.get_or_create(
                role=get_new_role(rel.role),
                organisation=Institution.objects.get(pk=rel.contact_id).organisations.first(),
                contact_relation=rel,
            )
        if rel.contact_type.model == 'team':
            Responsibility.objects.get_or_create(
                role=get_new_role(rel.role),
                organisation=Team.objects.get(pk=rel.contact_id).institution.organisations.first(),
                contact_relation=rel,
            )
        if rel.contact_type.model == 'person':
            Responsibility.objects.get_or_create(
                role=get_new_role(rel.role),
                individual=Person.objects.get(pk=rel.contact_id).individuals.first(),
                contact_relation=rel,
            )


# noinspection pep8-naming,unused-parameter
def reverse_migrate_common(apps, schema_editor):
    Person = apps.get_model("common", "Person")
    Team = apps.get_model("common", "Team")
    Institution = apps.get_model("common", "Institution")
    Organisation = apps.get_model("common", "Organisation")
    Individual = apps.get_model("common", "Individual")
    IndividualOrganisationRelation = apps.get_model("common", "IndividualOrganisationRelation")
    ContactRelation = apps.get_model("common", "ContactRelation")
    PersonInstitutionRelation = apps.get_model("common", "PersonInstitutionRelation")

    for organisation in Organisation.objects.all():
        address = None
        online_resource = None

        contact = organisation.contact_info.first()
        if contact:
            address = contact.address.first()
            online_resource = contact.online_resource.first()

        institution = Institution.objects.create(
            name=organisation.name,
            city=address.city if address else None,
            country=address.country if address else None,
            mail=address.electronic_mail_address if address else None,
            website=online_resource.linkage if online_resource else None,
        )
        organisation.institution = institution
        organisation.save()

    for individual in Individual.objects.all():
        address = None
        online_resource = None

        contact = individual.contact_info.first()
        if contact:
            address = contact.address.first()
            online_resource = contact.online_resource.first()

        person = Person.objects.create(
            first_name=individual.firstname,
            last_name=individual.lastname,
            mail=address.electronic_mail_address if address else None,
            website=online_resource.linkage if online_resource else None,
        )
        individual.person = person
        individual.save()

    relation: IndividualOrganisationRelation
    for relation in IndividualOrganisationRelation.objects.all():
        PersonInstitutionRelation.objects.create(
            person=relation.individual.person,
            institution=relation.organisation.institution,
            team=Team.objects.get_or_create(
                name=relation.team_name,
                institution=relation.organisation.institution
            ) if relation.team_name else None,
            from_date=relation.from_date,
            to_date=relation.to_date,
        )

    # ContactRelation
    for rel in ContactRelation.objects.all():
        rel.contact_type = ContentType.objects.get_for_model(rel.responsibilities.first().party.__class__)
        rel.contact_id = rel.responsibilities.first().party.id


# noinspection pep8-naming,unused-parameter
def migrate_bibliography(apps, schema_editor):
    Individual = apps.get_model("common", "Individual")
    Organisation = apps.get_model("common", "Organisation")
    Author = apps.get_model("bibliography", "Author")

    # Author
    for author in Author.objects.all():
        author.individual = Individual.objects.get(person_id=author.person_id)
        for institution in author.institutions.all():
            author.organisations.add(Organisation.objects.get(institution_id=institution.id))
        author.save()


# noinspection pep8-naming,unused-parameter
def reverse_migrate_bibliography(apps, schema_editor):
    Author = apps.get_model("bibliography", "Author")

    # Author
    for author in Author.objects.all():
        author.person = author.individual.person
        for organisation in author.organisations.all():
            author.institutions.add(organisation.institution)
        author.save()


# noinspection pep8-naming,unused-parameter
def migrate_equipment(apps, schema_editor):
    EquipmentModel = apps.get_model("equipment", "EquipmentModel")
    Maintenance = apps.get_model("equipment", "Maintenance")
    Platform = apps.get_model("equipment", "Platform")
    Equipment = apps.get_model("equipment", "Equipment")
    Responsibility = apps.get_model("common", "Responsibility")
    Institution = apps.get_model("common", "Institution")
    Team = apps.get_model("common", "Team")
    Person = apps.get_model("common", "Person")

    # EquipmentModel
    for e_model in EquipmentModel.objects.all():
        e_model.distributor = Responsibility.objects.get_or_create(
            role="Distrib",
            organisation=e_model.provider.organisations.first()
        )[0]
        e_model.save()

    # Maintenance
    for maintenance in Maintenance.objects.all():
        if maintenance.maintainer:
            maintenance.responsible_parties.add(
                Responsibility.objects.get_or_create(
                    role="Custodian",
                    individual=maintenance.maintainer.individuals.first()
                )[0]
            )
        if maintenance.maintainer_institution:
            maintenance.responsible_parties.add(
                Responsibility.objects.get_or_create(
                    role="Custodian",
                    organisation=maintenance.maintainer_institution.organisations.first()
                )[0]
            )

    # Platform
    for platform in Platform.objects.all():
        if platform.provider:
            platform.responsible_parties.add(
                Responsibility.objects.get_or_create(
                    role="Distrib",
                    organisation=platform.provider.organisations.first()
                )[0]
            )
        if platform.owner_id:
            if platform.owner_type.model == 'institution':
                platform.responsible_parties.add(
                    Responsibility.objects.get_or_create(
                        role="Owner",
                        organisation=Institution.objects.get(pk=platform.owner_id).organisations.first()
                    )[0]
                )
            if platform.owner_type.model == 'team':
                platform.responsible_parties.add(
                    Responsibility.objects.get_or_create(
                        role="Owner",
                        organisation=platform.owner.institution.organisations.first()
                    )[0]
                )
            if platform.owner_type.model == 'person':
                platform.responsible_parties.add(
                    Responsibility.objects.get_or_create(
                        role="Owner",
                        individual=platform.owner.individuals.first()
                    )[0]
                )

    # Equipment
    for equipment in Equipment.objects.all():
        if equipment.old_owner_id:
            if equipment.old_owner_type.model == 'institution':
                equipment.owner = Responsibility.objects.get_or_create(
                    role="Owner",
                    organisation=Institution.objects.get(pk=equipment.old_owner_id).organisations.first()
                )[0]
            if equipment.old_owner_type.model == 'team':
                equipment.owner = Responsibility.objects.get_or_create(
                    role="Owner",
                    organisation=Team.objects.get(pk=equipment.old_owner_id).institution.organisations.first()
                )[0]
            if equipment.old_owner_type.model == 'person':
                equipment.owner = Responsibility.objects.get_or_create(
                    role="Owner",
                    individual=Person.objects.get(pk=equipment.old_owner_id).individuals.first()
                )[0]
        equipment.save()


# noinspection pep8-naming,unused-parameter
def reverse_migrate_equipment(apps, schema_editor):
    Maintenance = apps.get_model("equipment", "Maintenance")
    EquipmentModel = apps.get_model("equipment", "EquipmentModel")
    Platform = apps.get_model("equipment", "Platform")
    ContentType = apps.get_model("contenttype", "ContentType")
    Equipment = apps.get_model("equipment", "Equipment")

    # EquipmentModel
    for e_model in EquipmentModel.objects.all():
        e_model.provider = e_model.distributor.organisation.institution
        e_model.save()

    # Maintenance
    for maintenance in Maintenance.objects.all():
        for responsible in maintenance.responsible_parties.all():
            if responsible.role == "Custodian":
                if responsible.individual:
                    maintenance.old_maintainer = responsible.individual.person
                if responsible.organisation:
                    maintenance.old_maintainer = responsible.organisation.institution
            maintenance.save()

    # Platform
    for platform in Platform.objects.all():
        for responsible in maintenance.responsible_parties.all():
            if responsible.role == "Distrib" and responsible.organisation:
                platform.provider = responsible.organisation.institution
            if responsible.role == "Owner":
                platform.owner_type = ContentType.objects.get_for_model(responsible.party.__class__)
                platform.owner_id = responsible.party.id
        platform.save()

    # Equipment
    for equipment in Equipment.objects.all():
        platform.owner_type = ContentType.objects.get_for_model(equipment.owner.party.__class__)
        platform.owner_id = equipment.owner.party.id
        equipment.save()


class Migration(migrations.Migration):
    dependencies = [
        ("common", "0012_responsible_party__schema"),
        ("bibliography", "0008_responsible_party__schema"),
        ("equipment", "0017_responsible_party__schema"),
    ]

    operations = [
        migrations.RunPython(migrate_common, migrations.RunPython.noop),

        migrations.RunPython(migrate_bibliography, reverse_migrate_bibliography),
        migrations.RunPython(migrate_equipment, reverse_migrate_equipment),

        migrations.RunPython(migrations.RunPython.noop, reverse_migrate_common),
    ]
