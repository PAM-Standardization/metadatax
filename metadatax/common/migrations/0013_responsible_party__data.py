from typing import Any

from django.db import migrations


# noinspection pep8-naming,unused-parameter
def clean_external_ids(apps, schema_editor):
    ResponsibleParty = apps.get_model("common", "ResponsibleParty")
    ResponsibleParty.objects.update(external_id=None)


# noinspection pep8-naming,unused-parameter
def migrate_common(apps, schema_editor):
    Person = apps.get_model("common", "Person")
    Team = apps.get_model("common", "Team")
    Institution = apps.get_model("common", "Institution")
    ResponsibleParty = apps.get_model("common", "ResponsibleParty")
    ContactInfo = apps.get_model("common", "ContactInfo")
    OnlineResource = apps.get_model("common", "OnlineResource")
    Address = apps.get_model("common", "Address")
    ResponsiblePartyParentRelation = apps.get_model("common", "ResponsiblePartyParentRelation")
    ContactRelation = apps.get_model("common", "ContactRelation")

    # Institution
    for institution in Institution.objects.all():
        party = ResponsibleParty.objects.create(
            kind="organization",
            name=institution.name,
            external_id=f"I-{institution.id}",
        )
        if institution.city or institution.country or institution.mail or institution.website:
            party.contact_info = ContactInfo.objects.create()
            party.save()
            if institution.website:
                OnlineResource.objects.create(
                    contact_info=party.contact_info,
                    linkage=institution.website,
                )
            if institution.city or institution.country or institution.mail:
                address = Address.objects.create(
                    contact_info=party.contact_info,
                    city=institution.city,
                    country=institution.country,
                )
                if institution.mail:
                    address.electronic_mail_address = [institution.mail]
                    address.save()

    # Team
    for team in Team.objects.all():
        party = ResponsibleParty.objects.create(
            kind="organization",
            name=team.name,
            external_id=f"T-{team.id}",
        )
        ResponsiblePartyParentRelation.objects.create(
            parent=ResponsibleParty.objects.get(external_id=f"I-{team.institution_id}"),
            child=party,
        )
        if team.mail or team.website:
            party.contact_info = ContactInfo.objects.create()
            party.save()
            if team.website:
                OnlineResource.objects.create(
                    contact_info=party.contact_info,
                    linkage=team.website,
                )
            if team.mail:
                Address.objects.create(
                    contact_info=party.contact_info,
                    electronic_mail_address=[team.mail]
                )

    # Person
    for person in Person.objects.all():
        party = ResponsibleParty.objects.create(
            kind="person",
            name=f"{person.first_name} {person.last_name}",
            external_id=f"P-{person.id}",
        )
        if person.mail or person.website:
            party.contact_info = ContactInfo.objects.create()
            party.save()
            if person.website:
                OnlineResource.objects.create(
                    contact_info=party.contact_info,
                    linkage=person.website,
                )
            if person.mail:
                Address.objects.create(
                    contact_info=party.contact_info,
                    electronic_mail_address=[person.mail]
                )

        for rel in person.institution_relations.all():
            ResponsiblePartyParentRelation.objects.create(
                parent=ResponsibleParty.objects.get(external_id=f"T-{rel.team_id}") if rel.team_id
                else ResponsibleParty.objects.get(external_id=f"I-{rel.institution_id}"),
                child=party,
                from_date=rel.from_date,
                to_date=rel.to_date,
            )

    # ContactRelation
    for rel in ContactRelation.objects.all():
        t = str(rel.old_contact_type.model)[0].upper()
        rel.contact = ResponsibleParty.objects.filter(external_id=f"{t}-{rel.old_contact_id}").first()
        rel.save()


# noinspection pep8-naming,unused-parameter
def reverse_migrate_common(apps, schema_editor):
    Person = apps.get_model("common", "Person")
    Team = apps.get_model("common", "Team")
    Institution = apps.get_model("common", "Institution")
    ResponsibleParty = apps.get_model("common", "ResponsibleParty")
    PersonInstitutionRelation = apps.get_model("common", "PersonInstitutionRelation")
    ContactRelation = apps.get_model("common", "ContactRelation")
    ContentType = apps.get_model("contenttype", "ContentType")

    institution_parties = ResponsibleParty.objects.filter(
        kind="organization",
        parents__isnull=True,
    )
    team_parties = ResponsibleParty.objects.filter(
        kind="organization",
        parents__isnull=False,
    )
    person_parties = ResponsibleParty.objects.filter(
        kind="person",
    )

    def get_team_institution(team_party):
        p = team_party.parents.first()
        while p.parents.exists():
            p = p.parents.first()
        return p

    for party in institution_parties:
        address = None
        online_resource = None
        if party.contact_info and party.contact_info.addresses.exists():
            address = party.contact_info.addresses.first()
        if party.contact_info and party.contact_info.online_resources.exists():
            online_resource = party.contact_info.online_resources.first()
        institution = Institution.objects.create(
            name=party.name,
            city=address.city if address else None,
            country=address.country if address else None,
            mail=address.electronic_mail_address if address else None,
            website=online_resource.linkage if online_resource else None,
        )
        party.external_id = f"I-{institution.id}"
        party.save()

    for party in team_parties:
        address = None
        online_resource = None
        if party.contact_info and party.contact_info.addresses.exists():
            address = party.contact_info.addresses.first()
        if party.contact_info and party.contact_info.online_resources.exists():
            online_resource = party.contact_info.online_resources.first()
        parent = get_team_institution(party)
        team = Team.objects.create(
            name=party.name,
            mail=address.electronic_mail_address if address else None,
            website=online_resource.linkage if online_resource else None,
            institution=Institution.objects.get(pk=parent.external_id.split('-')[1])
        )
        party.external_id = f"T-{team.id}"
        party.save()

    for party in person_parties:
        address = None
        online_resource = None
        if party.contact_info and party.contact_info.addresses.exists():
            address = party.contact_info.addresses.first()
        if party.contact_info and party.contact_info.online_resources.exists():
            online_resource = party.contact_info.online_resources.first()
        person = Person.objects.create(
            first_name=party.name.split()[0],
            last_name=party.name.split()[1] if len(party.name.split()) > 1 else "",
            mail=address.electronic_mail_address if address else None,
            website=online_resource.linkage if online_resource else None,
        )
        party.external_id = f"P-{person.id}"
        party.save()
        parent = party.parents.first()
        PersonInstitutionRelation.objects.create(
            person=person,
            institution=get_team_institution(parent) if parent.parents.exists()
            else Institution.objects.get(pk=parent.external_id.split('-')[1]),
            team=parent if parent.parents.exists() else None,
            from_date=party.parent_relations.get(parent=parent).from_date,
            to_date=party.parent_relations.get(parent=parent).to_date,
        )

    # ContactRelation
    contact_ct = ContentType.objects.filter(app_label="common", model__in=["person", "team", "institution"])
    for rel in ContactRelation.objects.all():
        rel.old_contact_type = contact_ct.get(model__startswith=rel.contact.external_id.split('-')[0])
        rel.old_contact_id = rel.contact.external_id.split('-')[1]


# noinspection pep8-naming,unused-parameter
def migrate_bibliography(apps, schema_editor):
    ResponsibleParty = apps.get_model("common", "ResponsibleParty")
    Author = apps.get_model("bibliography", "Author")

    # Author
    for author in Author.objects.all():
        author.person = ResponsibleParty.objects.get(external_id=f"P-{author.old_person_id}")
        for institution in author.old_institutions.all():
            author.organizations.add(ResponsibleParty.objects.get(external_id=f"I-{institution.id}"))
        author.save()


# noinspection pep8-naming,unused-parameter
def reverse_migrate_bibliography(apps, schema_editor):
    Person = apps.get_model("common", "Person")
    Institution = apps.get_model("common", "Institution")
    Author = apps.get_model("bibliography", "Author")

    # Author
    for author in Author.objects.all():
        author.old_person = Person.objects.get(pk=author.person.external_id.split('-')[1])
        organization: Any
        for organization in author.organizations.all():
            author.old_institutions.add(Institution.objects.get(organization.external_id.split('-')[1]))
        author.save()


# noinspection pep8-naming,unused-parameter
def migrate_equipment(apps, schema_editor):
    ResponsibleParty = apps.get_model("common", "ResponsibleParty")
    EquipmentModel = apps.get_model("equipment", "EquipmentModel")
    Maintenance = apps.get_model("equipment", "Maintenance")
    Platform = apps.get_model("equipment", "Platform")
    Equipment = apps.get_model("equipment", "Equipment")

    # EquipmentModel
    for e_model in EquipmentModel.objects.all():
        e_model.provider = ResponsibleParty.objects.get(external_id=f"I-{e_model.old_provider.id}")
        e_model.save()

    # Maintenance
    for maintenance in Maintenance.objects.all():
        if maintenance.old_maintainer:
            maintenance.maintainer = ResponsibleParty.objects.get(external_id=f"P-{maintenance.old_maintainer.id}")
        elif maintenance.old_maintainer_institution:
            maintenance.maintainer = ResponsibleParty.objects.get(
                external_id=f"I-{maintenance.old_maintainer_institution.id}")
        maintenance.save()

    # Platform
    for platform in Platform.objects.all():
        if platform.old_provider_id:
            platform.provider = ResponsibleParty.objects.filter(external_id=f"I-{platform.old_provider_id}").first()
        if platform.old_owner_id:
            t = str(platform.old_owner_type.model)[0].upper()
            platform.owner = ResponsibleParty.objects.filter(external_id=f"{t}-{platform.old_owner_id}").first()
        platform.save()

    # Equipment
    for equipment in Equipment.objects.all():
        if equipment.old_owner_id:
            t = str(equipment.old_owner_type.model)[0].upper()
            equipment.owner = ResponsibleParty.objects.filter(external_id=f"{t}-{equipment.old_owner_id}").first()
        equipment.save()


# noinspection pep8-naming,unused-parameter
def reverse_migrate_equipment(apps, schema_editor):
    Person = apps.get_model("common", "Person")
    Institution = apps.get_model("common", "Institution")
    Maintenance = apps.get_model("equipment", "Maintenance")
    EquipmentModel = apps.get_model("equipment", "EquipmentModel")
    Platform = apps.get_model("equipment", "Platform")
    ContentType = apps.get_model("contenttype", "ContentType")
    Equipment = apps.get_model("equipment", "Equipment")

    # EquipmentModel
    for e_model in EquipmentModel.objects.all():
        e_model.old_provider = Institution.objects.get(pk=e_model.provider.external_id.split('-')[1])
        e_model.save()

    # Maintenance
    for maintenance in Maintenance.objects.all():
        if maintenance.maintainer:
            t, pk = maintenance.maintainer.external_id.split('-')
            if t == 'I':
                maintenance.old_maintainer_institution = Institution.objects.get(pk=pk)
            elif t == 'P':
                maintenance.old_maintainer = Person.objects.get(pk=pk)
            maintenance.save()

    contact_ct = ContentType.objects.filter(app_label="common", model__in=["person", "team", "institution"])

    # Platform
    for platform in Platform.objects.all():
        if platform.provider:
            platform.old_provider = Institution.objects.get(pk=platform.provider.external_id.split('-')[1])
        if platform.owner:
            platform.old_owner_type = contact_ct.get(model__startswith=platform.owner.external_id.split('-')[0])
            platform.old_owner_id = platform.owner.external_id.split('-')[1]
        platform.save()

    # Equipment
    for equipment in Equipment.objects.all():
        if equipment.owner:
            equipment.old_owner_type = contact_ct.get(model__startswith=equipment.owner.external_id.split('-')[0])
            equipment.old_owner_id = equipment.owner.external_id.split('-')[1]
        equipment.save()


class Migration(migrations.Migration):
    dependencies = [
        ("common", "0012_responsible_party__schema"),
        ("bibliography", "0008_responsible_party__schema"),
        ("equipment", "0017_responsible_party__schema"),
    ]

    operations = [
        migrations.RunPython(migrations.RunPython.noop, clean_external_ids),
        migrations.RunPython(migrate_common, migrations.RunPython.noop),

        migrations.RunPython(migrate_bibliography, reverse_migrate_bibliography),
        migrations.RunPython(migrate_equipment, reverse_migrate_equipment),

        migrations.RunPython(migrations.RunPython.noop, reverse_migrate_common),
    ]
