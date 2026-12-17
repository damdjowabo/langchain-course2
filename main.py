import truststore

truststore.inject_into_ssl()

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()


def main():
    print("Hello from langchain-course2!")
    information = """
Elon Reeve Musk [ˈiːlɒn ˈɹiːv ˈmʌsk] (* 28. Juni 1971 in Pretoria, Südafrika) ist ein südafrikanisch-kanadisch-US-amerikanischer Unternehmer. Er wurde als Gründer und technischer Leiter des PayPal-Vorgängers X.com und des Raumfahrtunternehmens SpaceX sowie als Leiter und Mitinhaber des Elektroautoherstellers Tesla bekannt. Darüber hinaus gründete er weitere Unternehmen und hält seit 2022 eine Mehrheitsbeteiligung an dem Mikrobloggingdienst X (vormals Twitter).

Mit einem geschätzten Vermögen von etwa 700 Milliarden US-Dollar ist Musk der reichste Mensch der Welt. Mit seiner finanziellen und medialen Macht beeinflusst er in erheblichem Ausmaß – im Sinne seiner wirtschaftlichen und ideologischen Agenda – den öffentlichen politischen Diskurs weltweit. Neben seinen Aktivitäten in den Vereinigten Staaten, wo er der Republikanischen Partei Hunderte Millionen Dollar Wahlkampfhilfe zukommen ließ, unterstützt er rechtspopulistische und rechtsextreme Parteien in Europa und Südamerika. Durch seine Beiträge auf X wurde er auch für das Verbreiten von Verschwörungstheorien und für Äußerungen bekannt, die unter anderem als wissenschaftlich unhaltbar, irreführend, Panikmache, antisemitisch sowie als transphob kritisiert wurden.

Leben
Kindheit und Jugend in Südafrika
Musk wurde 1971 in Pretoria in Südafrika zur Zeit der Rassentrennung geboren. Er ist Sohn des kanadischstämmigen Models Maye Musk und des Elektromechanik-Ingenieurs Errol Musk. Er hat einen jüngeren Bruder, Kimbal, eine jüngere Schwester, Tosca, und vier Halbgeschwister aus späteren Beziehungen seines Vaters.[1][2.1] Durch geschäftlichen Erfolg seines Vaters war die Familie wohlhabend,[2.2] Nach der Scheidung seiner Eltern 1979 lebte er zwei Jahre mit seiner Mutter und seinen beiden Geschwistern in Durban, bevor er zurück nach Pretoria zu seinem Vater zog.[3]

Vom dritten Lebensjahr an besuchte Musk eine Vorschule,[4.1] danach eine private Primary School in Pretoria. Nach der Trennung seiner Eltern wechselte er an die ebenfalls private Glenashley Senior Primary School in Durban. Nach der Rückkehr zu seinem Vater besuchte er die staatliche Bryanston High School bei Johannesburg und die private Pretoria Boys High School, an der er schließlich seine Matric absolvierte.​[5][4.2]

Ab dem Alter von elf Jahren erlernte Musk die Programmierung von Heimcomputern, später die von Personal Computern. Er entwickelte mehrere Videospiele, deren Quelltext in Computerzeitschriften veröffentlicht wurde.​[4.3][2.3]


Während seiner Schulzeit erlebte Musk verschiedene Formen von Gewalt, und sein Vater ließ ihn zur Abhärtung an Überlebenstrainings-Camps teilnehmen, bei denen es nach Musks Darstellung zu gewaltsamen Übergriffen kam.[4.4] Weggefährten beschreiben den jungen Elon Musk als eigenwilligen, sozial unbeholfenen Außenseiter, der oft durch Geistesabwesenheit auffiel und bei Gleichaltrigen aneckte.​[4.5][2.4]

Eine Gesetzesänderung im Jahr 1988 ermöglichte es Musk, der seit seiner Kindheit eine Auswanderung in die USA anstrebte, die kanadische Staatsbürgerschaft seiner Mutter anzunehmen. Musk besuchte noch einige Monate lang Vorlesungen in Physik und Ingenieurwissenschaft an der Universität Pretoria, wanderte dann aber nach Erlangung der kanadischen Staatsbürgerschaft im Juni 1989 nach Nordamerika aus, auch weil er keinen Wehrdienst leisten wollte.​[2.5][4.6][6]

Studienzeit in Kanada und den USA
Mit 4000 Dollar von seinen Eltern ausgestattet flog Musk nach Kanada, wo er zunächst bei Verwandten in Waldeck (Saskatchewan)[2.6] und Vancouver unterkam und Gelegenheitsjobs nachging. Mutter und Schwester folgten ihm nach Kanada, und die Familie zog gemeinsam nach Toronto.[4.7] 1990 schrieb sich Musk an der Queen’s University in Kingston im Fach Betriebswirtschaftslehre ein.[2.7] An der Queens University lernte Musk die Literaturstudentin Justine Wilson kennen, die später seine erste Frau wurde.​[2.8]

1992 wechselte Musk an die University of Pennsylvania in Philadelphia, wo er bis 1995 blieb und jeweils einen Bachelor-Abschluss in Wirtschaftswissenschaften und Physik erwarb.[6][2.9] Zudem betrieb er mit einem Kommilitonen einen unlizenzierten Nachtclub, der Wochenendpartys veranstaltete.[2.10][4.8]

Ab 1994 reiste Musk mit seinem Bruder während der Semesterferien nach Kalifornien, wo er im Silicon Valley als Softwareentwickler arbeitete. Gemeinsam entwarfen sie Geschäftspläne für ein eigenes Internet-Unternehmen.[2.11] Zusammen mit seinem Bruder zog er nach Kalifornien. Mutter und Schwester folgten ihnen bald dorthin.[7][8]

Wirken in den USA
Im November 1995 gründete Musk mit seinem Bruder sein erstes Internetunternehmen, den Webverzeichnis-Dienstleister Global Link mit Sitz in Palo Alto.[9.1] Diese Tätigkeit als Unternehmer in den USA war illegal, da Musk damals nur ein Studentenvisum besaß.[10]
    """

    summary_template = """
    given the information {information} about the person I want you to create :
    1. a short summary 
    2. two interesting facts them
"""

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )

    llm = ChatOpenAI(model="gpt-5.1", temperature=0)
    chain = summary_prompt_template | llm
    response = chain.invoke({"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
