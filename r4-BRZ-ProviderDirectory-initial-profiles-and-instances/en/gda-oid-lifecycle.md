# Gda Oid Lifecycle - v0.1.0

## Gda Oid Lifecycle

### Modellierung von GDA-OIDs, Ressourcen-Hierarchien und Statusverwaltung

#### Grundsätze

Die GDA-OID (Gesundheitsdiensteanbieter-Object-Identifier) ist in diesem Implementation Guide der primäre fachliche Identifikator eines Gesundheitsdiensteanbieters (GDA).

Dies gilt sowohl für natürliche Personen (Practitioner), beispielsweise Ärztinnen, Ärzte und Hebammen, als auch für Organisationen (Organization), beispielsweise Ordinationen, Gruppenpraxen und Krankenanstalten.

Jedem GDA ist genau eine GDA-OID als primärer Identifikator zugeordnet. Eine GDA-OID identifiziert ausschließlich den GDA, für den sie vergeben wurde. Weitere fachliche Identifikatoren können ergänzend geführt werden. Die GDA-OID ist unabhängig von der technischen Ressourcen-ID (Resource.id).

#### Vergabe und Übernahme bestehender OIDs

Neu vergebene GDA-OIDs werden grundsätzlich unterhalb der folgenden Teilbäume des österreichischen eHealth-OID-Baums angelegt:

* Organizations `1.2.40.0.34.3.1`
* Practitioner `1.2.40.0.34.3.2`

Verfügt ein GDA bereits über eine für diesen Zweck geeignete und registrierte OID, kann diese unter Berücksichtigung der geltenden Registrierungs- und Vergaberegeln als GDA-OID übernommen werden.

Eine solche OID kann auch außerhalb der oben genannten Teilbäume liegen. Die Übernahme darf nicht zu einer mehrfachen primären Identifikation desselben GDA führen. Eine bereits offiziell zugewiesene GDA-OID ist vorrangig zu verwenden.

#### Natürliche Personen

Die GDA-OID einer natürlichen Person bleibt über deren gesamte Lebensdauer unverändert. Änderungen des Namens, des Tätigkeitsortes, der organisatorischen Zugehörigkeit oder der beruflichen Tätigkeit führen nicht zur Vergabe einer neuen GDA-OID. (TODO: ist das auch so, wenn GDA XY zuerst Hebamme und dann Arzt wird?)

Die GDA-OID identifiziert die Person unabhängig von ihren jeweiligen beruflichen Rollen und den Organisationen, für die sie tätig ist.

#### Einzelordinationen und Gruppenpraxen

Natürliche Personen und die Organisationen, in denen sie tätig sind, werden als eigenständige Entitäten identifiziert. Dies gilt gleichermaßen für Einzelordinationen und Gruppenpraxen.

Eine Gruppenpraxis besitzt eine eigene GDA-OID. Jede darin tätige Person behält ihre persönliche GDA-OID. Auch bei einer Einzelordination unterscheiden sich die GDA-OID der Ordination und jene der dort tätigen Person.

Der Eintritt in eine Praxis, der Austritt aus einer Praxis oder der Wechsel zwischen Praxen verändert die persönliche GDA-OID nicht.

#### Organisationen mit Suborganisationen

Organisationen können im Rahmen ihrer Registrierungsberechtigung innerhalb ihres eigenen OID-Unterbaums weitere OIDs zur Identifikation von Suborganisationen vergeben, beispielsweise für Abteilungen einer Krankenanstalt.

Eine solche Sub-OID identifiziert die jeweilige Suborganisation und ersetzt nicht die GDA-OID der übergeordneten Organisation. Nicht jede Sub-OID stellt automatisch eine registrierte GDA-OID dar.

Organisatorische Beziehungen werden in FHIR explizit, mittels `Organization.partOf`, abgebildet und dürfen nicht ausschließlich aus der OID-Struktur abgeleitet werden.

#### Krankenanstalten mit mehreren Standorten

Eine Krankenanstalt, die eine einzige organisatorische Einheit bildet, besitzt unabhängig von der Anzahl ihrer Standorte genau eine GDA-OID. Sie tritt nach außen unter dieser gemeinsamen GDA-OID auf.

In diesem Fall ist der Krankenanstalt eine gemeinsame vierstellige Krankenanstaltennummer (KANR) zugeordnet. Die Unterscheidung der einzelnen Standorte erfolgt über die jeweilige Sub-KANR. Unterschiedliche Sub-KANR begründen keine eigenständigen GDA-OIDs.

Die Standorte können als eigenständige Location-Ressourcen abgebildet werden, die auf dieselbe Organization verweisen. Die bloße Existenz mehrerer Standorte ist von der Existenz eigenständiger Suborganisationen zu unterscheiden.

#### Inaktivierung und Wiederverwendung

Eine einmal vergebene GDA-OID bleibt dauerhaft dem ursprünglich identifizierten GDA zugeordnet. Sie darf auch nach Beendigung der Tätigkeit einer Person, deren Ableben oder der Auflösung einer Organisation nicht an einen anderen GDA vergeben werden.

Wird ein GDA inaktiv, ist die entsprechende FHIR-Ressource mittels `Practitioner.active = false` beziehungsweise `Organization.active = false` als inaktiv zu kennzeichnen. Die bisherige GDA-OID bleibt in der Ressource erhalten, solange diese geführt wird, und ermöglicht weiterhin die eindeutige historische Zuordnung.

Wird derselbe GDA zu einem späteren Zeitpunkt wieder aktiv, ist bei fortbestehender Identität die bisherige GDA-OID weiterzuverwenden. Eine neue GDA-OID ist nicht allein aufgrund der zwischenzeitlichen Inaktivität zu vergeben.

##### Zusammenspiel von FHIR active und OID-Metadatenstatus

Es ist strikt zwischen dem operativen Status der FHIR-Ressource im eHVD und dem Metadaten-Status der OID im zentralen OID-Repository zu unterscheiden:

* FHIR-Status (`Practitioner.active` / `Organization.active`): 
* Kennzeichnet die fachliche/operative Aktivität des GDA im laufenden Betrieb.
* Wird ein GDA inaktiv (z. B. durch Ruhestand, temporäre Schließung einer Ordination oder Ableben), wird die FHIR-Ressource über `active = false` als inaktiv gekennzeichnet.
* Die vergebene GDA-OID bleibt in der FHIR-Ressource unverändert erhalten, um bestehende Referenzen und die historische Zuordnung in Alt- und Archivdokumenten eindeutig zu gewährleisten.
* Bei einer späteren Wiederaufnahme der Tätigkeit wird die bestehende GDA-OID unverändert weiterverwendet.
 
* OID-Repository-Metadatenstatus (`status`): 
* Beschreibt den technisch-administrativen Zustand der OID im OID-Verzeichnis der Stammregistrierungsstelle (EHSREG): 
* `active`: Die OID ist gültig, bestätigt und aktiv im Register eingetragen.
* `inactive`: Die OID wurde durch eine andere OID ersetzt.
* `retired`: Die OID war ehemals gültig, ist außer Kraft gesetzt und darf für neue Datenaustausch-Vorgänge nicht mehr verwendet werden.
* `invalid`: Der Registrierungsantrag wurde zurückgewiesen oder die OID von vornherein als ungültig erklärt.
 
 

##### Alias-OID?

Eine Alias-OID (Synonym-OID) ist ein Verweis auf eine andere, primäre OID. Das eigentliche Objekt existiert weiterhin nur einmal, wird aber aus technischen oder organisatorischen Gründen über eine zweite OID verlinkt.

Alias-OIDs kommen vor allem in diesem Zusammenhang vor allem vor, wenn ein Objekt bereits in einem externen OID-Baum (z. B. international) oder einem anderen Teilbaum registriert wurde, kann im eHealth-Teilbaum eine Alias-OID hinterlegt werden, die auf die ursprüngliche OID verweist.

Da Alias-OIDs einen erhöhten administrativen Aufwand bedeuten, müssen sie bei der Stammregistrierungsstelle (EHSREG) explizit begründet werden. Sie dienen als Brücke bei technischen Einschränkungen und ersetzen nicht die primäre OID-Struktur.

#### Referenzen

* Leitfaden Object Identifier (OID) für das österreichische Gesundheitswesen, Version 1.0.0
* OID-Verwaltung im österreichischen Gesundheitsportal https://www.gesundheit.gv.at/service/professional/it-services/oid-verwaltung.html

