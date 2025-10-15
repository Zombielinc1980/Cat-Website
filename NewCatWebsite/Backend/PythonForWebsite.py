#!/usr/bin/env python3
# MadeUpAssignment.py
# (Interactive CLI preserved; optional Flask API with --serve)
# Lincoln Gilbert
# 10/7/2025 (updated)

import os
import sys
import argparse

# PIL (only needed for showing images in CLI mode)
try:
    from PIL import Image
    PIL_AVAILABLE = True
except Exception:
    PIL_AVAILABLE = False

# --- Data moved into dictionaries for reuse ---
cat_info = {
    "Siamese": ("Siamese cats are known for their very beautiful blue eyes and how vocal they can be with the ones "
                "they are attached to. They can be very playful and very affectionate as well. They are also very "
                "territorial and when there is an area closed off to them, they will throw hissy fits until they are "
                "allowed access to it."),
    "Persian": ("Persian cats are known for their long, fluffy fur and their flat faces that look like an old man. "
                "They have very large eyes and very thick coats. They are very lazy and love to be treated like royalty. "
                "They come with various health issues though that you as the owner need to make sure you care for."),
    "Tuxedo": ("Tuxedo Cats are recognizable by their black and white fur that makes them look as if they are wearing a tuxedo. "
               "They are very playful and very affectionate as well. They are one of the smartest cat breeds and can be trained "
               "to do many tricks. They are often known as show cats for how easily they can do tricks."),
    "Orange": ("Orange cats are very identifiable by how orange their fur is. Orange cats are predominantly male and female orange "
               "cats are very rare. They are probably the most affectionate out of all the cat breeds and are very playful. "
               "Cat owners alike agree to the joke that orange cats are the dumbest out of all the cat breeds because of their behavior."),
    "Calico": ("Calico cats are known for their very beautiful coats consisting of white, black and orange fur in various unique patterns. "
               "They are very sassy cats but are also very loyal and affectionate as well. Unlike orange cats, calico cats are predominantly "
               "female and male calico cats are about 1 in 3000 of every calico kitten born."),
    "Russian Blue": ("Russian Blue cats are probably one of the more expensive breeds of cat. Their coats are a gorgeous combination of blue and grey. "
                     "They are very vocal and lazy as well. They are great family cats with how affectionate and playful they are which "
                     "makes them perfect to have around children."),
    "Black Cat": ("Black cats have always been seen as the 'unlucky cat' because of the common superstition that they bring bad luck. This "
                  "obviously isn't true. Black cats are very active and playful. They also are known for how prominent their eye colors are. "
                  "Like many other cats they are very loyal to their owners but they are also very adventurous and will probably try to go outside."),
    "Maine Coon": ("The Maine Coon is one of the largest and most majestic domestic cat breeds, known for its luxurious long coat, tufted ears, and bushy"
                  " raccoon-like tail. Originating from the northeastern United States, particularly Maine, this breed is well-adapted to cold climates "
                  "thanks to its dense, water-repellent fur. Despite their size, Maine Coons are famously gentle and affectionate, earning them the "
                  "nickname “gentle giants.” They are intelligent and sociable cats that love spending time with their families, often following their "
                  "humans from room to room. Maine Coons are also playful and curious, maintaining a kitten-like spirit well into adulthood. They "
                  "typically get along well with other pets and children, making them an ideal family cat. Their voices are surprisingly soft, often "
                  "communicating with chirps and trills rather than meows. Regular grooming is important to maintain their coat, but their personality "
                  "and loyalty make them well worth the effort."),
    "Bengal":("Bengal cats are known for their wild, exotic appearance that resembles a miniature leopard. Their coats have distinct rosettes or marbled "
              "patterns, often shimmering with a golden or iridescent sheen. This breed was developed by crossing domestic cats with the Asian leopard cat, "
              "combining wild beauty with a friendly, energetic personality. Bengals are incredibly intelligent and athletic, loving to climb, run, and play "
              "with puzzle toys. They often enjoy water — a rare trait among cats — and may even hop into the shower with their owners. Social and outgoing, "
              "Bengals form strong bonds with their humans and can become quite talkative when seeking attention. Because of their high energy, they thrive "
              "in active households where they receive plenty of mental and physical stimulation. With proper care, Bengals make affectionate, loyal companions "
              "who bring excitement and fun to any home."),
    "Sphynx": ("The Sphynx cat is a unique and striking breed known for its hairless appearance, which showcases its wrinkled skin and large, expressive ears. "
               "Despite their lack of fur, Sphynx cats are incredibly affectionate and social, often described as 'dog-like' in their loyalty and desire for human "
               "companionship. They are playful and energetic, enjoying interactive toys and games with their owners. Due to their hairlessness, Sphynx cats require "
               "regular bathing to remove oils that would normally be absorbed by fur, as well as protection from extreme temperatures. Their skin can be warm to the touch, "
               "and they often seek out sunny spots or cozy blankets to stay comfortable. Sphynx cats are known for their curious and outgoing personalities, making them "
               "a delightful addition to any household willing to meet their special care needs."),
    "Ragdoll": ("The Ragdoll is a large, affectionate cat known for its docile temperament and striking blue eyes. True to their name, Ragdolls often go limp when picked "
                "up, relaxing completely in their owner’s arms. They have soft, semi-long fur and a color-point pattern similar to Siamese cats, but with a fluffier, plush "
                "texture. Ragdolls are often described as “dog-like” because they enjoy following their owners around, greeting them at the door, and sometimes even playing "
                "fetch. They are social and gentle, making them perfect for families with children or other pets. Unlike many cats, Ragdolls tend to tolerate handling "
                "well and prefer lounging near their humans rather than exploring high places. Though they are calm by nature, they still appreciate interactive playtime. "
                "Regular grooming keeps their coats smooth and mat-free. With their loving demeanor and stunning appearance, Ragdolls are often considered one of the "
                "sweetest and most beautiful cat breeds."),
    "British Shorthair": ("The British Shorthair is one of the oldest and most beloved cat breeds in the world, instantly recognizable by its round face, large golden eyes, "
                          "and dense, plush coat. Often associated with the classic “British Blue” color, this breed actually comes in many shades and patterns. British "
                          "Shorthairs are calm, loyal, and affectionate but not overly clingy. They enjoy spending time with their humans but also appreciate quiet independence. "
                          "These cats have a dignified yet friendly personality and get along well with children and other pets. Because they are not as hyperactive as some "
                          "breeds, they adapt well to apartment living. Their thick fur requires regular brushing to reduce shedding. British Shorthairs are often called the "
                          "“teddy bears” of the cat world — sturdy, soft, and irresistibly cuddly. They are a great match for anyone seeking a loving but low-maintenance "
                          "companion with timeless charm."),
    "Abyssinian": ("The Abyssinian is one of the most ancient and elegant cat breeds, often associated with the cats depicted in ancient Egyptian art. Known for their ticked,"
                   " short coat that gives off a warm, glowing appearance, Abyssinians have a regal, athletic look and an outgoing, adventurous personality. They are extremely"
                   " intelligent and active, always seeking out new things to explore. Abyssinians love climbing to high spots and watching the world from above, often "
                   "described as “the acrobats of the cat world.” Despite their independent streak, they form deep bonds with their humans and love interactive play. They "
                   "aren’t lap cats but prefer to be nearby, supervising everything. Their curious nature makes them great candidates for training and puzzle toys. With their "
                   "combination of beauty, intelligence, and playful spirit, Abyssinians bring endless entertainment and affection to any household willing to keep up with "
                   "their energy"),
    "Scottish Fold": ("The Scottish Fold is a charming and distinctive cat breed, instantly recognizable by its unique folded ears that give it an owl-like appearance. "
                      "Originating in Scotland, these cats have a round face, large expressive eyes, and a plush coat that can be short or long. Scottish Folds are known for their "
                      "sweet, calm temperament and affectionate nature, often forming strong bonds with their human families. They enjoy being involved in daily activities but are not overly "
                      "demanding of attention. Their playful side emerges in interactive games, but they also appreciate lounging and cuddling. Due to the genetic mutation that causes their "
                      "folded ears, Scottish Folds require special care to monitor for potential ear infections and joint issues. Regular grooming helps keep their coat healthy and shiny. "
                      "With their endearing looks and gentle personality, Scottish Folds make wonderful companions for families and individuals alike."),
    "American Bobtail": ("The American Bobtail is a robust, medium-to-large cat with a distinctive short “bobbed” tail that can range from a small nub to a few inches long; the tail is"
                         " the breed’s signature but not its only charm. They have a wild, rugged appearance—broad head, high cheekbones, and expressive eyes—balanced by a surprisingly "
                         "gentle, affectionate temperament. American Bobtails are known for being social and adaptable: they enjoy family time, get along with children and other pets, and "
                         "can adapt to apartment living if given enough mental stimulation. These cats are playful but not hyperactive; they like interactive toys, puzzle feeders, and "
                         "climbing. Their coat can be short or medium and typically requires regular grooming to keep the undercoat tidy and reduce shedding. Health-wise they are "
                         "generally sturdy, though like any purebred cat they benefit from routine vet care and dental checks. Many owners describe American Bobtails as dog-like in "
                         "loyalty—following family members through the house, greeting visitors, and responding to their name—making them affectionate, entertaining companions for active "
                         "households and gentle families alike"),
    "American Curl": ("American Curls are instantly recognizable because of their unique ears that curl backwards in a graceful arc. The curl appears in kittens and becomes more pronounced "
                      "as they grow; both ears curl and give the cat a permanently surprised, alert look. Beyond the ears, American Curls have a sweet and friendly disposition: they’re affectionate "
                      "without being clingy, enjoy interactive play, and often form strong bonds with their humans. They are adaptable to many living situations and tend to get along well with "
                      "children and other pets. Their coats come in short- and long-haired varieties and in a wide range of colors and patterns. Grooming needs are moderate—regular brushing keeps "
                      "longer coats tangle-free, while short-hair varieties are low-maintenance. Physically they are medium-sized with muscular bodies and expressive eyes. The breed prides "
                      "itself on being playful even into adulthood and often retains a kitten-like curiosity. Health concerns are minimal when responsibly bred; the ear curling trait itself "
                      "requires gentle handling of ears and regular checks for cleanliness. Overall, the American Curl is a delightful combination of distinctive looks and a warm, "
                      "people-friendly personality."),
    "American Shorthair": ("The American Shorthair is a classic, dependable cat known for its balanced build, round face, and dense, short coat that comes in many colors and patterns "
                           "(famously the silver tabby). Bred originally for pest control in North America, the breed developed into a hardy, healthy companion: calm, even-tempered, and friendly."
                           " American Shorthairs are popular family cats because they cope well with children, strangers, and other pets. They are neither excessively needy nor aloof—comfortable "
                           "with affection but also content to relax independently. Their moderate energy level makes them suitable for households that offer playtime without constant "
                           "supervision. Grooming is straightforward: a regular weekly brush keeps shedding under control, and routine care is minimal. Health-wise, they tend to be robust compared "
                           "to some fancy breeds, but regular veterinary checkups, dental care, and weight management are important. Owners often praise the American Shorthair’s longevity, "
                           "steady personality, and adaptability. If you want a beautiful, low-drama cat that’s affectionate, playful occasionally, and reliable—this breed is an excellent all-around choice."),
    "American Wirehair": ("The American Wirehair is a rare and distinctively textured breed with a springy, resilient coat caused by a natural mutation. The coat’s wiry guard hairs and soft undercoat make it "
                          "feel crimped and dense; it’s low-shedding and uniquely tactile to pet. Wirehairs generally have a sturdy, medium-sized frame and a friendly, calm temperament. They are sociable and"
                          " enjoy interacting with their human families, yet they aren’t needy; they adapt well to both active households and quieter homes. Playful without being high-strung, they respond well "
                          "to interactive toys, scratching posts, and occasional play sessions. Grooming is simple—occasional brushing and the usual veterinary care—and their coat doesn’t mat like long-haired "
                          "breeds. Because the breed is uncommon, finding a responsible breeder is important; reputable breeders screen for health and temperament. Wirehairs are appreciated for their unusual "
                          "coat, balanced personality, and resilience. If you want a cat that’s a little offbeat in looks but steady in companionship, the American Wirehair is an under-appreciated gem."),
    "Balinese": ("The Balinese is essentially a long-haired Siamese-type cat—elegant, svelte, and striking—yet with a softer, flowing coat. They share the colorpoint pattern and intelligent, vocal nature of"
                 " Siamese lines but tend to be slightly less demanding thanks to their plush fur and mellowing temperament. Balinese cats have wedge-shaped heads, almond-shaped blue eyes, and a graceful, "
                 "athletic body. They are exceptionally intelligent and communicative, using a wide range of vocalizations to interact with their family. Social and people-oriented, they dislike long periods "
                 "of solitude and do best in homes where someone is around much of the day or where they have another friendly pet for company. Their coat requires regular grooming to prevent tangles and to "
                 "maintain the silky texture, but it’s not as high-maintenance as some full long-haired breeds because Balinese fur is fine and lies close to the body. They enjoy puzzle toys, interactive"
                 " play, and learning tricks. Health considerations include the usual hereditary screenings; responsible breeders monitor for common feline issues. Overall, Balinese cats combine striking "
                 "looks with intelligence and loving companionship—excellent for owners who want an interactive, beautiful cat that’s also softer in personality than the more vocal, high-energy Siamese."),
    "Birman": ("Birmans are known for their gentle, affectionate nature and their striking appearance: colorpoint markings like the Siamese, contrasted with deep-blue eyes and white “gloves” on their paws. "
               "This semi-longhaired breed has a silky coat that doesn’t mat easily, provided regular grooming is done. Birmans are calm and people-oriented, preferring to be close to family members without "
               "being overly demanding. They adapt well to households with children and other pets and are often described as patient and tolerant. Unlike some high-energy breeds, Birmans enjoy lounging "
               "and quiet companionship but will engage in play when prompted. Their temperament is often described as balanced: affectionate, loyal, and serene. Healthwise, Birmans can live long, healthy "
               "lives with appropriate veterinary care, routine vaccinations, dental checks, and attention to weight management. Many owners appreciate their quiet demeanor, soft fur, and affectionate "
               "tendencies. They make excellent companions for families, couples, or singles who want a loving, stable cat that is both beautiful and easygoing."),
    "Bombay": ("Bombays were deliberately bred to resemble a miniature black panther: glossy jet-black coats, copper or gold eyes, and a sleek, muscular body. They’re not a “black cat” pattern but a "
               "specific breed developed by crossing sable Burmese with black American Shorthairs to achieve that deep, shimmering black coat. Bombays are highly social and affectionate cats; they enjoy "
               "interaction, are often described as curious and playful, and can be quite vocal about their desires. They thrive on companionship and do best when they have regular human contact or another "
               "pet companion. Their short coat is low-maintenance—regular brushing to remove loose hair is usually sufficient. Bombays are intelligent and often trainable, enjoying puzzle feeders and "
               "games that challenge their minds. They are generally healthy but benefit from routine veterinary care. This breed is ideal for owners who like the dramatic look of an all-black cat combined "
               "with a friendly, outgoing personality and a strong desire to be part of the family’s daily life."),
    "Chartreux": ("The Chartreux is a historic French breed famed for its plush blue-gray coat, rounded face, and warm, copper to gold eyes. These cats are solidly built, quietly confident, and possess a "
                  "gentle temperament. Chartreux cats are affectionate yet reserved; they bond closely with their families but don’t demand constant attention. They often exhibit a quiet sense of humor "
                  "and are known for being good hunters with an intelligent, observant nature. Their dense double coat is water-resistant and has a woolly undercoat that needs regular brushing to control "
                  "shedding—especially during seasonal molts. Chartreux are generally healthy and were historically prized for both their companionship and rodent-controlling skills. They adapt well to "
                  "family life but retain a dignified independence. Many owners find them both loyal and low-key—cats that enjoy play and interaction, but also long naps in quiet sunspots. If you want a "
                  "dignified, affectionate cat with a vintage European charm and a sweet, calm personality, the Chartreux is a lovely choice."),
    "Cymric": "The Cymric is essentially the long-haired variety of the Manx cat (no tail or a shortened tail is common), but it’s recognized as its own look by some registries. Cymrics have rounded bodies, broad chests, and a very thick, medium-to-long double coat that requires regular grooming to avoid mats—especially around the neck and hindquarters. The tailless (or short-tailed) trait is the breed’s hallmark and comes from a naturally occurring mutation, which gives them a compact, powerful look and a unique way of moving—almost rabbit-like when they hop. Cymrics are known for being playful, affectionate, and intelligent; they bond strongly with family members, enjoy interactive play, and often have a curious, outgoing nature. Because of the genetic tail mutation, responsible breeders screen for spinal issues and other health concerns common to tailless breeds. Regular vet care, weight management, and attention to grooming keep Cymrics healthy and comfortable. If you want a robust, distinctive cat with soft, long fur and a uniquely expressive appearance, the Cymric is a striking option.",
    "Devon Rex": ("The Devon Rex is a small to medium cat with a pixie-like face, large ears, and an extremely short, curly coat that is soft and unusually textured. These cats look playful and impish and behave accordingly: full of energy, curiosity, and a love of interaction. Devons are highly intelligent and enjoy learning tricks, playing fetch, or exploring vertical spaces. They’re also very people-oriented—often following their owners around, demanding to be involved in daily activities, and enjoying lap time despite their energetic streak. Their coat, while short, needs gentle care: because it’s curly and sparse in places, harsh brush strokes are not needed, and some owners prefer gentle finger-stroking to keep the fur tidy. Because of their thin coat, Devons appreciate warmth and often seek sunny spots or cuddles. They are generally healthy but may have breed-specific concerns that breeders watch for. For households wanting an affectionate, playful, and unusually attractive companion who behaves like both a cat and a small dog, the Devon Rex is a wonderful, entertaining choice."),
    "Egyptian Mau": ("The Egyptian Mau stands out as the only naturally spotted domestic cat breed; its coat is marked with random, distinct spots on a shimmering background, creating a wild but elegant look. Mau cats are medium-sized, muscular, and known for speed and agility—they’re among the fastest domesticated breeds. Their temperament blends loyalty, intelligence, and a gentle independent streak: they often form strong bonds with family members and can be cautious around strangers. Maus are playful and enjoy interactive activities, high perches, and toys that let them run and pounce. The coat is short and easy to groom, with a natural sheen that benefits from occasional brushing. Health-wise they’re generally robust, though like all breeds, they benefit from routine veterinary care. Egyptian Maus are also notable for their expressive, slightly worried look—large gooseberry-green eyes and a unique facial expression. They make engaging companions for active households who can provide mental and physical stimulation; their combination of speed, loyalty, and distinctive spotted coat makes them a favored breed for those who love an athletic, handsome cat."),
    "Exotic Shorthair": ("The Exotic Shorthair is basically a short-coated version of the Persian—think Persian features (round face, flat nose, big eyes) but with a plush, easy-care short coat. Bred to offer Persian temperament with less grooming, Exotics inherit the calm, affectionate, and gentle personality of Persians: they like curling up on laps, slow play, and peaceful households. Their short coat still benefits from regular brushing to keep loose fur in check and reduce hairballs, but it’s far easier than maintaining a long Persian coat. Exotics can be prone to the same facial-related health considerations as Persians due to the brachycephalic (flat-faced) conformation—those include breathing sensitivity, tear-duct issues, and dental crowding—so veterinary screening and attentive care are important. Behaviorally they are placid, social, and love predictable routines. If you want the sweet, mellow personality and cute flat-faced look of a Persian but without the heavy grooming, the Exotic Shorthair is a perfect compromise."),
    "Havana Brown": ("The Havana Brown is a sleek, medium-sized cat known for its distinctive rich, warm brown (chocolate) coat and green eyes—a result of careful selective breeding. The breed has an elegant yet sturdy body, prominent muzzle, and expressive personality. Havana Browns are social, affectionate, and often have a playful side that persists into adulthood. They enjoy interaction with humans but aren’t hyperactive; they strike a pleasant balance between lap-cat and playful companion. Coat care is minimal—regular brushing and routine health care keep them in good condition. The Havana Brown is an attentive and curious cat who often prefers to be where the family is. They are a less commonly seen breed, cherished by owners for their beautiful uniform coat color and personable temperaments. For someone seeking a moderate-energy, affectionate companion with an elegant chocolate coat, the Havana Brown is a memorable choice."),
    "Japanese Bobtail": ("The Japanese Bobtail is a culturally significant and ancient breed from Japan, famed for its short, pom-pom-like tail and lively personality. These cats often appear in traditional Japanese art and folklore, where their tail and cheerful temperament are celebrated. Japanese Bobtails come in short- and long-haired varieties but are typically easy to groom. Known for their playful, affectionate, and talkative nature, they enjoy interactive play, toys, and reasonably high activity levels. They tend to be intelligent, trainable, and sometimes even dog-like in their loyalty—following family members and greeting guests. The tail mutation is harmless and produces an expressive tail carried in a high, happy curl or pom. These cats are adaptable to homes with children and other pets and are often described as cheerful entertainers. Their lively temperament and cultural history make them an engaging breed for people who want an active, communicative, and charming companion animal."),
    "Javanese": ("The Javanese breed (in some registries considered a long-haired Oriental-type) is sleek, elegant, and highly social. With the long, silky coat of the Balinese and the vocal, inquisitive nature of Orientals, Javanese cats love interaction and mental stimulation. They’re agile and graceful, often preferring to be part of household activity and relishing playtime, puzzle feeders, and learning new tricks. The coat is longer than short-haired Orientals but usually lies close to the body and is relatively low-maintenance compared with other long-haired breeds; occasional brushing keeps it shiny and tangle-free. Javanese cats are affectionate and form strong bonds with their families; they dislike long periods alone and do best with company or a second pet. They are also talkative and will happily “chat” with their people. If you want a sociable, intelligent cat that’s both elegant and interactive, the Javanese is an excellent match."),
    "Korat": ("The Korat is a naturally occurring breed from Thailand celebrated for its silvery-blue coat and striking green eyes. Korats are medium-sized with a heart-shaped face and an active, affectionate temperament. They’re often reserved with strangers but form deep bonds with family members, showing loyalty and a quiet, attentive nature. Korats are intelligent and playful, enjoying interactive toys and games that stimulate their keen minds. Their short, single coat requires minimal grooming, though regular brushing helps preserve the sheen. Culturally, Korats were considered a symbol of good luck in their native Thailand and were often given as auspicious gifts. The breed is generally healthy when responsibly bred and is appreciated for being both lively and gentle. If you want an elegant, loyal companion with a unique metallic-blue coat and a calm but playful personality, the Korat is a lovely, historically rich choice."),
    "LaPerm": "LaPerms are defined by their curly, springy coats that can range from loose waves to tight ringlets—on both long- and short-haired varieties—resulting from a spontaneous genetic mutation. Their curls make them irresistibly tactile, and they come in many colors and patterns. Beyond the coat, LaPerms are known for affectionate, outgoing temperaments: they are friendly with families, good with children and other pets, and enjoy interactive play. Their curls require gentle grooming—combing carefully to avoid tugging and helping to keep curls neat—though they aren’t highly demanding. LaPerms often display dog-like loyalty; they’ll follow owners around and enjoy being involved in daily life. Because the coat is unusual, many owners adore the texture and uniqueness of the breed. Health-wise, LaPerms are generally robust, but as always, responsible breeding and routine veterinary care ensure lifelong well-being. If you want an affectionate, curly-coated companion that’s both playful and loving, the LaPerm is a charming pick.",
    "Lykoi": ("The Lykoi, sometimes called the “werewolf cat,” has a distinctive partially hairless, patchy coat and a wild, angular facial appearance. The look comes from a natural mutation affecting hair growth, not hybrids with wild species; the result is a striking, roan-coated cat with expressive eyes and a lean build. Despite their dramatic looks, Lykois are affectionate, intelligent, and playful. Many owners report they’re curious, dog-like in social behavior, and enjoy active play sessions and puzzle toys. Because hair loss can vary individually, some Lykois have more bare patches and require gentle skin care and sun protection; regular vet checks ensure skin health. Their coats don’t mat in the way long-haired cats do, but their skin can be sensitive, so bathing and skin-care routines may be needed occasionally. The Lykoi’s uncommon appearance and engaging temperament make them a conversation-starting companion; they’re best for owners who appreciate unconventional looks and are prepared for occasional specialized care."),
    "Munchkin": ("Munchkins are notable for their short legs caused by a natural genetic mutation—giving them a distinct, low-to-the-ground appearance similar to a corgi dog in feline form. Despite the short legs, Munchkins move normally, run, and jump with surprising agility. They are lively, affectionate, and social, often enjoying interactive play and human company. Their personalities tend to be outgoing and bold: they’re curious explorers who love toys and activity but are also content with cuddles. Coat lengths vary from short to long, so grooming needs depend on the variety; longhaired Munchkins benefit from regular brushing. Because of the dwarfism gene, ethical breeding and health screenings are important to ensure no compromised spinal or joint problems—responsible breeders prioritize welfare. For families seeking a playful, affectionate, and diminutive companion that retains normal cat behaviors but with an adorable short-legged silhouette, the Munchkin can be a delightful, entertaining pet."),
    "Nebelung": ("The Nebelung is a rare, graceful, long-haired breed related to the Russian Blue, known for a shimmering blue-gray coat and vivid green eyes. Unlike the Russian Blue (which you excluded), Nebelungs have a lush, semi-long plume tail and a soft, silky coat requiring moderate grooming to prevent tangles. Personality-wise, Nebelungs are gentle, reserved, and loyal; they form close bonds with their human families and tend to be shy with strangers. They enjoy quiet companionship, perching near their people and observing household activities. Intelligent and playful, they appreciate interactive toys and a calm environment. Routine grooming, dental care, and wellness checks keep Nebelungs healthy; they do well in family settings or with single owners who provide gentle attention. Their elegant looks combined with a sensitive, affectionate temperament make them ideal for owners who want a refined, calm companion with a slightly shy, deeply loyal nature."),
    "Norwegian Forest Cat": ("The Norwegian Forest Cat (Norsk skogkatt) is a rugged, large-boned breed developed to survive the Scandinavian climate—with a thick double coat, tufted ears, and a plumed tail that provides insulation. They have a muscular build and are excellent climbers with an adventurous nature. Despite their wild appearance, Norwegian Forest Cats are affectionate and friendly, bonding with family members while retaining an independent streak. They enjoy climbing, exploring, and playing, so tall cat furniture and safe outdoor access (if possible) make them very happy. Grooming is seasonal: the dense undercoat needs more frequent brushing in molting seasons to manage shedding, while routine grooming keeps the coat healthy. Health-wise they are robust but should be monitored for genetic conditions like hip dysplasia in larger specimens. The breed’s combination of hardy outdoorsy traits with a gentle indoor personality makes them well-suited for active families who can provide environmental enrichment and interaction."),
    "Ocicat": ("Ocicats look wild thanks to their distinct spotted coats, but they are entirely domestic—bred by crossing Abyssinians, Siamese, and American Shorthairs to create a clean, tawny-spotted pattern. Ocicats are energetic, playful, and highly social; they often enjoy the company of humans and other pets and relish interactive play and puzzle toys. They tend to be intelligent and trainable, sometimes learning tricks or fetching. The short, glossy coat is easy to maintain with occasional brushing. Ocicats need mental and physical stimulation to stay satisfied; their outgoing personality makes them unsuitable for very quiet or static environments. They’re loyal and love to be near family members, often greeting guests and playing enthusiastically. If you want a striking, wild-looking cat with an affectionate, playful temperament that thrives on activity and interaction, the Ocicat is a lively and loyal companion."),
    "Oriental Shorthair": ("The Oriental Shorthair is a sleek, svelte, highly vocal breed that shares ancestry with the Siamese but comes in an enormous range of colors and patterns. Their lithe bodies, large ears, and almond-shaped eyes give them a refined look. Orientals are intensely social, intelligent, and demand interaction; they bond closely with their humans, often becoming “shadow” cats who follow owners around the house. They’re talkative and will happily “chat” throughout the day. Their short coat is low-maintenance; regular brushing and routine checks are sufficient. Because of their social needs, they do best in homes where someone is present a lot of the time or where there’s another pet companion. Orientals excel with puzzle toys, training, and playtime. For owners wanting a highly interactive, expressive, and elegant cat that thrives on companionship and mental stimulation, the Oriental Shorthair delivers both personality and practicality."),
    "Pixiebob": ("Pixiebobs are striking cats often bred to resemble North American wildcats—stocky, muscular, with spotted or blotched patterns and sometimes short tails. They are not wild hybrids but domestic cats selected for a primitive, bobcat-like appearance. Pixiebobs are affectionate, social, and often dog-like in loyalty—known to follow family members, play fetch, and enjoy outdoor exploration on a leash or in secure spaces. They are generally friendly with children and other pets. Coat textures and colors vary, but their personality is consistently outgoing and people-oriented. Because of selective breeding for particular looks, responsible breeders ensure healthy temperaments and screen for genetic issues. Pixiebobs offer adventurous families a robust, outgoing companion that looks wild but behaves like a loving domestic cat; they’re ideal for owners who enjoy interactive play and an engaging, loyal pet."),
    "Ragamuffin": ("Ragamuffins are large, sweet-natured cats known for their plush, dense coats and teddy-bear facial expression. Related to Ragdolls historically, they are affectionate, gentle, and patient—often described as calm giants who love cuddling and being handled. Ragamuffins enjoy family life, tolerate children and other pets well, and do best in loving, predictable environments. Their semi-long coat requires regular grooming to prevent mats and maintain a soft texture. Personality-wise they are placid and social, preferring to be near their people and often happy to sit on laps. Health-wise, responsible breeding and wellness checks support long, comfortable lives; owners should attend to dental care and overall fitness. If you want a big, docile, and loving “lap cat” with a soft coat and an affectionate disposition, the Ragamuffin is a classic comfort companion."),
    "Savannah": ("The Savannah cat is a dramatic hybrid breed created by crossing an African serval with domestic cats, producing a tall, lanky, and athletic feline with large ears, long legs, and bold spotted coats. They range widely in size depending on generation (F1s can be very large), and many owners describe them as dog-like in loyalty and behavior: they can be trainable, enjoy leash walks, and often greet owners at the door. Savannahs are highly intelligent and extremely energetic; they require abundant enrichment — tall cat trees, puzzle feeders, and safe spaces to run — or they’ll create their own high-energy mischief. Because of their serval ancestry, the earliest generations retain strong hunting instincts and need careful socialization around smaller pets. Savannah coats vary from tawny- to golden-grounded patterns to charcoal, always with striking contrast. Their voices are distinctive, and their curiosity is infectious; they excel with owners experienced in handling intelligent, active breeds and who can commit to their enrichment needs. "),
    "Scottish Straight": ("The Scottish Straight is essentially the straight-eared counterpart to the Scottish Fold, sharing the same rounded face, large eyes, and plush body type but without the folded ear gene. Physically they have broad, rounded heads and dense coats (which may be short or long depending on the line). Temperamentally, Scottish Straights are calm, affectionate, and adapt well to family life: they tend to be patient with children and get along with other household pets. Because they lack the cartilage-fold mutation that causes the folded ear, Scottish Straights avoid the specific cartilage/joint health issues associated with Scottish Folds, making them a preferable choice for owners concerned about those risks. Their personality is typically a sweet balance of playfulness and dignity — not hyperactive, but engaged and responsive to human company. Grooming needs depend on coat length; long-haired Straights benefit from weekly brushing to avoid mats. Overall, Scottish Straights are a low-drama, loving breed that brings the classic “rounded” aesthetic without the ear-related genetics."),
    "Selkirk Rex": ("The Selkirk Rex is famous for its plush, curly coat—sometimes described as “poodle-like” curls—on a sturdy, rounded body. This breed’s curls can be found in long- or short-haired varieties and come in many colors and patterns. Selkirk Rex cats are typically laid-back, friendly, and adaptable; they enjoy companionship, playful moments, and gentle cuddling. Because of the curly coat, grooming requires care to keep the curls from matting; many owners find that gentle combing and occasional bathing help maintain a healthy coat. Selkirks are sociable and tolerant, making them good family cats who enjoy being part of the household action without being overly demanding. They are generally healthy with proper care and screening. For people who want a calm, affectionate cat with an unusual, cuddly coat texture, the Selkirk Rex is an appealing and charming choice."),
    "Serengeti": ("The Serengeti breed was developed to recreate the wild, elegant look of servals while remaining fully domestic—long-legged, with spotted coats and large ears—without wild ancestry in most programs. Serengetis are athletic, energetic, and love vertical spaces; they excel at climbing and leaping and enjoy games that allow sprinting and stalking. Temperamentally they are social and affectionate but require stimulation: interactive play, tall cat trees, and adventurous enrichment help keep them happy. Coat care is straightforward; short hair is easy to maintain. Because of their long limbs and energetic nature, they’re best in active households that provide plenty of playtime. They can be very loyal and form strong bonds with their families, often greeting visitors and showing curious intelligence. If you want a sleek, athletic cat with a wild look and a playful, energetic personality, the Serengeti offers an exotic aesthetic with a domestic temperament."),
    "Siberian": ("The Siberian cat is a sturdy, medium-to-large breed from Russia with a dense, water-resistant triple coat that helps them thrive in cold climates. They are agile, strong climbers with a playful, affectionate nature and are often described as dog-like in loyalty—following owners around and enjoying interactive play. Siberians are intelligent and adapt well to families and other pets; they balance activity with calm, relaxing indoor behavior. Their coat needs seasonal grooming—more frequent brushing during molting—to prevent mats and reduce hairballs. The breed is reputed to be relatively healthy and robust, and some owners note fewer issues with common breed-specific diseases. Siberians are great for active families who want an energetic but loving cat that enjoys both play and snuggles, with a luxe, weather-resistant coat that makes them look like a noble, hardy companion."),
    "Singapura": ("Singapuras are one of the smallest cat breeds, prized for their petite size, large eyes, and unique sepia-toned ticked coat. Despite their small stature, Singapuras are lively, curious, and affectionate; they enjoy interactive play but also adapt well to indoor apartment life due to their size. They are social with family members, often curious about daily activities, and they enjoy being in the same room as their people. Grooming is minimal because of the short coat; regular brushing and routine veterinary care suffice. Singapuras are energetic and alert, with an endearing mix of kitten-like playfulness and mature affection. Their distinctive compact appearance and outgoing personality make them a delightful option for people who want a small, active, and personable companion."),
    "Snowshoe": ("The Snowshoe is a striking breed that combines the colorpoint pattern of Siamese-type cats with white “boots” on the paws—hence the name. They typically have bright blue eyes and a short, glossy coat. Snowshoes are social, affectionate, and often very people-oriented—they enjoy being part of household activity and can be quite talkative. They’re playful and intelligent, responding well to interaction, toys, and training. Grooming needs are modest; regular brushing and dental care are helpful. Snowshoes tend to be loyal and good with children and other pets when socialized. If you want an attractive, affectionate cat with the best traits of colorpoint breeds but a distinctive marked look, the Snowshoe is an appealing, family-friendly choice."),
    "Somali": ("The Somali is essentially a long-haired Abyssinian—athletic, fox-like in appearance with a full, bushy tail and a rich, ticked coat that shimmers. Somalis are lively, intelligent, and playful; they love climbing, exploring, and engaging in interactive play. They’re affectionate and often follow their humans around, preferring to be involved in family activities while still enjoying independent exploration. Their coat needs regular grooming—brushing several times a week keeps the fluffy tail and coat in top condition. Somalis are active and thrive in stimulating environments with tall climbing spaces and engaging toys. For those who want a beautiful, energetic, and affectionate cat that combines wild elegance with domestic devotion, the Somali is a stellar match."),
    "Tonkinese": ("Tonkinese cats are a lively, affectionate breed developed by crossing Siamese and Burmese lines to produce a cat that blends the sociability and muscular build of Burmese with the intelligence and vocal charm of Siamese. They’re medium-sized, deceptively strong, and typically display a silky short coat in “mink,” “point,” or “solid” patterns with warm, expressive eyes that range from aqua to blue depending on coloration. Tonkinese are notable for their engaging personalities: highly people-oriented, playful throughout life, and often described as conversational — they’ll let you know their opinions in a pleasant, softer tone than a Siamese. Their intelligence makes them excellent at learning tricks, playing fetch, or navigating puzzle toys; they thrive on mental stimulation and companionship. Because they dislike long periods of isolation, Tonkinese are happiest in homes where someone is present frequently or where there’s a friendly companion animal. They’re generally healthy when responsibly bred and enjoy being included in family routines and interactive play. "),
    "Turkish Angora": ("The Turkish Angora is an ancient, elegant breed prized for its fine, silky single coat, plumed tail, and graceful, refined body. Often seen in a pristine white coat with dazzling eyes (blue, green, amber, or odd-eyed combinations), Angoras are agile, playful, and intelligent. They form close bonds with family members and enjoy active play, climbing, and interactive toys. Their semi-long coat is finer than many long-haired breeds and doesn’t mat easily, but regular grooming helps keep the plumed tail and silky fur healthy. Turkish Angoras are vocal and affectionate, often showing curiosity and a spirited personality. They adapt to families and apartment life when provided with vertical space to climb. For lovers of regal, silky-coated cats with lively personalities and affectionate bonds, the Turkish Angora is a classic and beautiful choice."),
    "Turkish Van": ("The Turkish Van is notable for its distinctive colored markings primarily on the head and tail, leaving a mostly white body—a “van” pattern—and an often water-loving personality (many Vans enjoy water play). They are muscular, semi-longhaired cats with a resilient, single-to-double coat that requires moderate grooming. Turkish Vans are active, athletic, and intelligent; they enjoy climbing, exploring, and games that let them jump and run. They can be affectionate and loyal, developing close attachments to their families. Historically from the Lake Van region of Turkey, they are admired for both their striking coloration and playful, outgoing temperament. If you want a bold, active cat who may even enjoy water, the Turkish Van combines unique looks with energetic companionship."),
    "Toyger": ("Toygers were selectively bred to look like a small, striped tiger—bold black striping on a rich orange background—while remaining fully domestic in temperament. They are medium-to-large, muscular, and athletic, with a distinctive striped pattern designed to mimic the appearance of wild tigers. Toygers are social, intelligent, and playful; they enjoy interactive play and problem-solving activities. Their short coat is easy to groom, and their active, curious temperament makes them a good fit for households that can provide environmental enrichment and engagement. Toygers tend to bond strongly with their humans and can be affectionate without being overly demanding. If you want a dramatic, tiger-like aesthetic combined with a loving, energetic companion, the Toyger provides striking looks with domestic charm."),
    "Manx": ("The Manx is famous for its taillessness or very short tail—another naturally occurring mutation—paired with a round, powerful body and strong hindquarters. Manx cats are agile jumpers, excellent mousers, and often quite playful and affectionate. Their personality leans social and loyal; many Manx cats enjoy playing fetch and being part of family activities. Grooming varies with coat length (ranging from short to long in the Cymric/Manx spectrum), so brushing frequency depends on the variety. Because of the spinal mutation that causes taillessness, responsible breeding and health screening are important to minimize potential skeletal or nerve issues. Manx cats are sturdy, adaptable companions with a delightful combination of playful energy, affectionate loyalty, and a unique silhouette that many owners love."),
    "Himalayan": ("The Himalayan is essentially a colorpoint cat with the long, luxurious coat of the Persian—resulting from deliberate crossings of Persians and Siamese to combine Persian fur with Siamese color patterns. Himalayans have round faces, big eyes, and a plush coat requiring regular grooming to prevent mats and maintain their luxurious fur. Temperamentally they tend to be calm, affectionate, and somewhat sedentary—preferring lap time and predictable routines to frantic play. Because of the Persian facial structure, Himalayans can be prone to similar issues (tear staining, breathing sensitivity), so veterinary attention and daily care are important. Their striking blue eyes and soft colorpoint markings make them visually stunning, and their sweet, mellow personalities make them perfect lap companions for quiet households or families that appreciate a relaxed, loving pet with beautiful long fur."),
    "Aegean": ("The Aegean cat is a natural breed that hails from the Cycladic Islands of Greece. Known as one of the oldest domestic cat types, it has developed naturally without human intervention. The Aegean is a medium-sized, muscular cat with a semi-long coat and a striking bicolor or tricolor pattern—typically white with blue, red, or black patches. Their almond-shaped green eyes and agile build reflect their origins as adept hunters and seafarers, often seen around fishing ports. Aegean cats are social, intelligent, and enjoy human companionship, making them excellent family pets. They are also known for their love of water—an uncommon trait among felines—and their playful but gentle demeanor. Because they evolved outdoors in the Greek islands, they are hardy, healthy, and adaptable to different living conditions. Today, they remain a national treasure of Greece and a symbol of the country’s ancient bond with cats."),
    "Aphrodite Giant": ("The Aphrodite Giant, native to Cyprus, is a large, elegant cat breed believed to have ancient origins tracing back thousands of years. Known for its athletic build and impressive size, the breed often displays strong musculature, long limbs, and a bushy tail. Its thick, water-resistant coat comes in both short and semi-long varieties, offering protection against the island’s changing climate. Despite their powerful appearance, Aphrodite Giants are gentle, affectionate, and highly social. They bond deeply with their families, displaying dog-like loyalty and a calm temperament that makes them excellent companions for children and other pets. Their expressive almond-shaped eyes and wedge-shaped head give them a distinctive look. Historically, these cats lived freely in the mountains of Cyprus, developing keen hunting instincts and strong independence. Today, the Aphrodite Giant is celebrated for combining ancient heritage with modern domestic charm, symbolizing the natural beauty and resilience of Cyprus."),
    "Arabian Mau": ("Originating from the Arabian Peninsula, the Arabian Mau is one of the few truly natural cat breeds—developed through centuries of adaptation to desert life. With sleek bodies, long legs, and short coats, Arabian Maus are built for endurance and heat resistance. Their large, alert eyes and prominent ears make them exceptional hunters and observers. The breed’s coat can come in a variety of colors, including white, tabby, and spotted patterns. Despite their wild ancestry, Arabian Maus are friendly, loyal, and energetic companions. They are social cats that bond strongly with families and are known for their intelligence and curiosity. They thrive in active households where they can explore and play, yet they remain affectionate and people-oriented. Arabian Maus are minimal shedders, low maintenance, and naturally healthy due to their strong genetics. This breed embodies the balance between elegance and ruggedness, carrying the mystique of desert survival and companionship."),
    "Asian": ("The Asian cat, also known as the Malayan, is a group of cat breeds developed in the United Kingdom in the 1980s. It originated from Burmese cats crossed with Chinchilla Persians, resulting in a feline with the Burmese’s personality and a variety of stunning coat colors and patterns. Asians are medium-sized, muscular cats with expressive eyes and a short, glossy coat that can come in solid, shaded, smoke, or tabby variations. They are affectionate, intelligent, and highly social animals that love attention from their owners. Their playful yet gentle nature makes them ideal for families with children or other pets. Asians are also known for being vocal and communicative, expressing their emotions freely. Their temperament blends the confidence of the Burmese with the calmness of the Persian, creating a well-balanced and charming companion. Curious and interactive, Asian cats thrive on mental stimulation and close bonds with humans."),
    "Asian Semi-longhair": ("The Asian Semi-longhair, also called the Tiffanie, is a variation of the Asian group bred in the UK. It was developed from crosses between Burmese and Chinchilla Persians, inheriting the long, silky coat of the latter and the lively temperament of the former. These cats are elegant, medium-sized, and well-muscled, with expressive eyes and plumed tails. Their coats can appear in numerous colors and patterns, including shaded, smoke, and tabby varieties. The Tiffanie is affectionate, intelligent, and thrives on companionship. They enjoy being part of family activities and are often described as “shadow cats” because they follow their owners from room to room. Despite their luxurious appearance, their grooming needs are moderate. With their calm demeanor and playful curiosity, Asian Semi-longhairs combine sophistication with affection, making them perfect for families looking for a beautiful yet interactive feline companion."),
    "Australian Mist": ("The Australian Mist is a relatively new breed created in Australia during the late 20th century by crossing the Burmese, Abyssinian, and domestic shorthair cats. This blend produced a friendly, gentle, and strikingly patterned cat. Known for its misted coat—featuring a background color with delicate spots or marbling—the breed’s soft appearance matches its affectionate personality. Australian Mists are medium-sized with short, dense coats and expressive green eyes. They are known for their even temperament and adaptability to indoor life, making them ideal apartment cats. They rarely scratch or bite, which makes them great for families with children. Intelligent and sociable, they love being the center of attention but also enjoy lounging in cozy spaces. As one of the few truly Australian cat breeds, the Australian Mist represents the country’s focus on breeding temperament-first cats that embody companionship, calmness, and charm."),
    "Bambino": ("The Bambino cat is a distinctive hybrid breed created by crossing the Sphynx and Munchkin cats. It combines the hairlessness of the Sphynx with the short legs of the Munchkin, producing a unique and playful appearance. Bambinos are small to medium-sized, with wrinkled skin, large ears, and an affectionate disposition. Despite their unusual look, they are agile, outgoing, and full of personality. These cats love attention and thrive on human contact, often following their owners around the house. Bambinos are intelligent, curious, and love to explore, though their short legs may limit their jumping ability. Because of their hairlessness, they require regular bathing to remove oils from their skin. The breed is ideal for people looking for an affectionate, low-shedding pet with a quirky personality. Though controversial among some breeders, Bambinos have gained popularity for their loving nature and distinctive appearance."),
    "Brazilian Shorthair": ("The Brazilian Shorthair is Brazil’s first officially recognized native cat breed, developed from the street cats of Brazil. These cats have medium, muscular bodies with short, sleek coats that come in many colors and patterns. They are known for their athletic build, expressive almond-shaped eyes, and adaptability. The breed was formally standardized in the 1980s to preserve Brazil’s natural feline population. Brazilian Shorthairs are intelligent, energetic, and affectionate companions that form deep bonds with their families. They’re highly social and get along well with children and other pets. Their curious, playful personalities make them ideal indoor companions, though they love having space to explore. Naturally healthy and low-maintenance, they require minimal grooming. Their temperament strikes a perfect balance between independence and affection, making them a symbol of Brazil’s unique blend of natural evolution and modern refinement."),
    "Burmilla": ("The Burmilla is a graceful, medium-sized breed that originated as an unplanned cross between a Chinchilla Persian and a Burmese; breeders refined the line to create a cat with a shimmering shaded coat and a warm temperament. Visually, Burmillas are prized for their delicate “smoke” or shaded coat effects — a bright, luminous undercoat with darker tipping that gives the impression of silver or sparkle. They have rounded heads, expressive eyes, and a compact, muscular build. In temperament, Burmillas combine playful curiosity with affectionate calm: they enjoy interactive play but are equally content to relax on a lap. Highly social and people-friendly, they form strong bonds with family members and generally get along with children and other pets. Grooming is moderate — short to semi-long coats require regular brushing to keep the shining effect and minimize loose hair. Because the breed was developed with health and temperament in mind, Burmillas tend to be robust and adaptable, offering an elegant yet easygoing companion for many households. "),
    "California Spangled": ("Developed in the United States during the 1980s, the California Spangled cat was bred to resemble a wild leopard while maintaining a domestic temperament. Its creator, Paul Casey, aimed to inspire appreciation for wildlife conservation. The breed features a sleek, athletic body covered in dramatic spotted patterns, giving it a wild appearance. Despite its exotic look, the California Spangled is affectionate, intelligent, and highly social. They love human interaction and dislike being left alone for long periods. Their athleticism and intelligence make them excellent climbers and problem solvers. With large eyes and expressive faces, they are both beautiful and engaging. Although the breed never became widely popular, it remains admired for its symbolic connection to wildlife preservation and its affectionate, playful demeanor. The California Spangled represents an ideal blend of beauty, awareness, and domestic companionship."),
    "Chantilly-Tiffany": ("The Chantilly-Tiffany is a rare breed known for its luxurious semi-long chocolate-brown coat and golden eyes. First developed in North America in the 1960s, this breed was once thought to be extinct but has been revived through careful breeding. The Chantilly has a soft, silky coat that requires minimal grooming and a calm, affectionate nature that makes it a wonderful companion. These cats form deep attachments to their owners and are often described as “velcro cats” because they prefer to stay close to their humans. They are moderately playful, intelligent, and gentle, thriving in quiet homes where they receive consistent affection. Their voice is soft and melodic, and they are known for their polite, communicative behavior. The Chantilly-Tiffany’s elegance, loyalty, and understated beauty make it a hidden gem among cat breeds, beloved by those lucky enough to know them."),
    "Colorpoint Shorthair": ("The Colorpoint Shorthair is a close relative of the Siamese, developed by breeding Siamese cats with American Shorthairs and other breeds to produce a wider range of color points beyond the traditional seal, chocolate, blue, and lilac. Recognized for its elegant body, almond-shaped blue eyes, and short, fine coat, this breed comes in over a dozen point colors, including red, cream, and tortie. Colorpoint Shorthairs are intelligent, vocal, and affectionate—traits they inherit from their Siamese ancestry. They form intense bonds with their families and thrive on attention, often following their owners around and engaging in “conversation.” Despite their refinement, they are playful and love interactive toys. They do best in environments with companionship and mental stimulation. Known for their beauty, intelligence, and charm, Colorpoint Shorthairs bring both the sophistication of Siamese cats and a delightful diversity of color and personality to the feline world."),
    "Chausie": ("The Chausie is a relatively modern breed developed by crossing domestic cats with the jungle cat (Felis chaus) to capture an athletic, wild appearance while keeping a domestic temperament. Chausies are medium-to-large, long-bodied, and leggy with distinctly tall ears and an alert, expressive face. They are bred to emphasize athleticism and agility: Chausies love to run, jump, and explore high perches, so vertical space and energetic play are essential for their wellbeing. Despite the wild look, well-bred Chausies have friendly, intelligent, and curious temperaments; they often bond strongly with families and can be remarkably affectionate if socialized early. Because the breed was developed with hybrid ancestry, breeders carefully manage genetics to minimize reversion to wild behavior and to ensure sound temperaments for domestic life. Chausies require regular mental and physical stimulation and do best in active homes that can provide climbing structures, interactive toys, and time to play. For an owner seeking a bold, athletic cat that’s still partnerable and loyal, Chausie can be an invigorating choice. "),
    "Cyprus": ("The Cyprus cat is a naturally occurring breed native to the island of Cyprus, where it has thrived for centuries in both mountainous and coastal regions. Closely related to but distinct from the Aphrodite Giant, the Cyprus cat is generally medium-sized, muscular, and agile. It has a dense coat that can vary in length and color, often featuring tabby patterns or solid hues. This breed’s origins are ancient — archaeological evidence suggests cats like the Cyprus breed lived alongside humans on the island over 9,000 years ago. These cats are well-adapted to the Mediterranean climate, known for their independence, intelligence, and excellent hunting skills. Cyprus cats are affectionate but not overly clingy, forming strong bonds with their families while maintaining a streak of self-reliance. They are excellent climbers, energetic explorers, and loyal companions, embodying a balance between wild ancestry and domestic warmth."),
    "Khao Manee": ("The Khao Manee is an ancient, rare breed from Thailand, historically prized by Thai royalty and often called the “Diamond Eye” cat for its striking, often odd-colored eyes set against a pure white coat. Khao Manees are medium-sized and muscular with a short, close-lying coat that lacks an undercoat; their nose leather and paw pads are typically pink. What makes the Khao Manee especially prized is the eye color — many have one blue eye and one golden or green eye (odd-eyed), while others may carry two jeweled hues — and their presence in Thai poems and royal lore dates back centuries. Temperamentally, Khao Manees are lively, playful, and social: they enjoy human company and can be quite affectionate, but they are also independent and intelligent. Because they are so rare, securing a responsibly bred Khao Manee is difficult and often expensive; conservation and preservation efforts in Thailand and abroad aim to protect the breed’s heritage and health. "),
    "Korn Ja": ("The Korn Ja is a lesser-known, regionally cherished Thai variety often described as a sleek, monochrome domestic type with striking yellow or gold eyes and a short coat in shades of black, lilac, or gray. While not a long-established standardized international breed, Korn Ja cats are valued locally for their uniform coat color and friendly, people-oriented temperaments — in some traditions they are thought to bring good luck. Physically they tend to be small-to-medium with lithe bodies, alert expressions, and expressive ears. Personality-wise, Korn Ja cats are typically curious, affectionate, and adaptable to family life; they bond with humans and often thrive in interactive households where they receive play and attention. Because Korn Ja lacks the broad recognition of global registries, descriptions can vary between breeders and regional sources; nevertheless, the breed’s clean, single-colored aesthetics and personable temperament make it an appealing local treasure in Thai feline culture."),
    "Kurilian Bobtail": ("The Kurilian Bobtail is a sturdy, natural breed from the Kuril Islands and parts of Russia and the Pacific Rim, recognized for its compact, powerful body and distinctive short, pom-pon tail. They come in both short- and long-haired varieties and display a wide array of colors and patterns, often with a rugged, slightly wild look. Kurilian Bobtails are praised for their excellent hunting skills, strong musculature, and adaptability to harsh climates. Despite their robust working-cat roots, they’re known to be affectionate and gentle with family members — social, intelligent, and sometimes dog-like in loyalty and trainability. They appreciate active play, water access on occasion, and environments that provide vertical climbing spaces. Their tail is caused by a natural mutation and varies greatly between individuals, which is part of the breed’s charm. Overall, Kurilian Bobtails are hardy, loving companions that combine a wild silhouette with a domestic, loyal heart."),
    "Minskin": ("The Minskin is a deliberate hybrid breed developed in the United States to produce a tiny, affectionate cat with a plush, suede-like coat in color patches and short legs. Created by crossing Munchkin cats with Sphynx, Burmese, and Devon Rex lines, Minskins retain the short-legged stature of Munchkins while often having sparse or partial hair (a “fuzzy” coat in select areas) that gives them a cuddly, toddler-sized appearance. Minskins are known for their playful, outgoing, and affectionate personalities; they often behave like perpetual kittens, enjoying lap time and interactive play. Because many Minskins have reduced fur coverage, they require skin care and warmth (blankets, cozy spots) and might need protections against sun and cold. Their temperament is social, loving, and adaptable to family life; they bond closely with owners and often get along well with other pets. The Minskin is an attention-loving, small companion breed suited to people who want a compact, lively, and affectionate cat."),
    "Oriental Longhair": ("The Oriental Longhair is a long-coated member of the Oriental family, developed from Oriental Shorthair lines to produce a sleek, elegant cat with a flowing, silky coat covering a long, lithe body. They share the Oriental’s wedge-shaped head, large ears, and outgoing, talkative personality but have a semi-long coat that lies close to the body and produces an elegant silhouette. Oriental Longhairs are extremely social, playful, and vocal — they form strong bonds with people and often require lots of interactive attention and mental stimulation. They come in an astonishing array of colors and patterns, reflecting the Oriental group’s broad palette. Grooming is moderate: weekly brushing helps control loose hair and keeps the coat shining. Because of their high social needs, they do best in homes where someone is present often or where they have another companion animal. For owners who want a stylish, chatty, and involved feline partner, the Oriental Longhair is a superb match. "),
    "Russian White": ("The Russian White is a rare and elegant breed developed from the Russian Blue lineage. While it shares the same graceful, slender body, wedge-shaped head, and vivid green eyes as the Blue, the Russian White is distinguished by its pristine, snowy coat. Its fur is short, dense, and plush, creating a soft, silvery sheen under light. Bred initially in the 1970s by crossing Russian Blues with white-coated domestic cats, the goal was to preserve the Blue’s gentle temperament and intelligence while introducing a pure white variation. Russian Whites are affectionate but not clingy, preferring quiet companionship over constant attention. They are known for their soft voices, keen intelligence, and loyal nature, often forming a strong bond with one person. These cats thrive in calm environments where they can observe and engage at their own pace. Their serene beauty, intelligence, and dignified manner make them ideal companions for tranquil households."),
    "Russian Tabby": ("The Russian Tabby is a lesser-known but equally graceful counterpart to the Russian Blue, White, and Black. Like its siblings, it features a lithe, muscular body, almond-shaped green eyes, and a short, plush double coat — but with a variety of tabby patterns that give each cat a distinct personality in appearance. These may include classic swirls, stripes, or spotted markings in shades of silver, blue, or brown. The Russian Tabby is intelligent, observant, and slightly reserved around strangers, but affectionate with family. They possess a calm, thoughtful nature and prefer quiet companionship over chaos. While they’re not overly demanding, they enjoy gentle play and mental engagement, often watching their surroundings with quiet curiosity. Their soft, dense fur and serene demeanor make them soothing companions. The Russian Tabby beautifully blends the refinement of the Russian lineage with the timeless charm of traditional tabby markings."),
    "Russian Black": ("The Russian Black is another member of the Russian cat family, sharing the elegant body, vivid green eyes, and short, dense double coat typical of the Russian Blue. What sets the Russian Black apart is its rich, jet-black fur, which shimmers with a subtle silvery undertone under natural light. This striking coat gives the cat an air of mystery and sophistication. Like its relatives, the Russian Black is intelligent, gentle, and deeply loyal to its human family. They tend to be reserved around strangers but affectionate and playful with those they trust. Their quiet, calm demeanor makes them ideal for peaceful homes. Russian Blacks enjoy interactive play and mental stimulation, excelling at learning routines and even simple tricks. They are graceful yet athletic, moving with quiet confidence. With their sleek beauty, intelligence, and loyal disposition, Russian Blacks embody elegance and quiet strength in feline form."),
    "Sam Sawet": ("“Sam Sawet” (sometimes spelled Sam-Savet or Sam Sawet) references an older Thai/Indochinese cat type often discussed alongside traditional Thai and Siamese varieties—representing old-style color patterns and native Thai landraces. These cats frequently have refined conformation similar to Thai cats: wedge-shaped heads or classic rounded types, warm temperaments, and strong bonds with families. In traditional contexts, Sam Sawet types might be associated with particular color patterns or regional bloodlines within Thailand and neighboring countries. They are usually social, vocal, and affectionate, enjoying interactive play and human company, but they may also retain more independent instincts reflective of traditional landrace cats. Because the term “Sam Sawet” is less standardized internationally, descriptions can vary by region; breeders and cultural historians sometimes use different names for similar local types. If you’d like, I can look up a specific registry’s standard for “Sam Sawet” or show traditional Thai references to nail down an exact standardized description for your program."),
    "Sokoke": ("The Sokoke, originating from the Arabuko-Sokoke Forest in Kenya, is one of the rarest naturally occurring cat breeds in the world. This elegant cat has a lean, athletic body and a distinctive “African tabby” coat pattern that resembles wood grain. Its large, almond-shaped eyes are typically amber or green, giving it a sharp and alert expression. Sokokes are known for their strong social bonds, both with humans and other animals, and are remarkably intelligent and communicative. They enjoy interactive play and can even learn to open doors or fetch toys. Their temperament is a balance between independence and affection—they enjoy companionship but rarely become clingy. Because of their forest ancestry, they are agile climbers and fast runners. The Sokoke’s exotic appearance, wild roots, and gentle spirit make it a fascinating and loyal companion that embodies the beauty of Africa’s natural world."),
    "Donskoy": ("The Donskoy, also known as the Don Sphynx, is a unique hairless breed that originated in Russia during the late 1980s. Unlike the Sphynx cat, whose hairlessness comes from a recessive gene, the Donskoy’s baldness is caused by a dominant gene. These cats may be completely hairless or develop a light, peach-fuzz-like coat, sometimes shedding it seasonally. Donskoys are medium-sized with muscular builds, large ears, and expressive almond-shaped eyes. Known for their affectionate, loyal, and playful personalities, they form strong bonds with their families and love to be the center of attention. They are intelligent and curious, often learning to open doors or perform tricks. Because of their lack of fur, they require regular skin care to remove oils. The Donskoy’s warmth, friendliness, and striking appearance make them both unusual and deeply endearing companions."),
    "Dragon Li": ("The Dragon Li, also known as the Chinese Li Hua or Li Hua Mao, is a natural breed originating from China. It is one of the few cat breeds developed from local Chinese domestic cats rather than imported ones. The Dragon Li features a strong, muscular body with a short, dense golden-brown tabby coat and distinctive black ticking. Its vivid green or yellow eyes and slightly square-shaped face give it a wise, ancient expression. These cats are intelligent, loyal, and independent, often forming strong attachments to one person or household. They are skilled hunters with quick reflexes and enjoy interactive play. Despite their independence, Dragon Lis are affectionate and social within their family, thriving on respect and companionship. They are low-maintenance and naturally healthy, representing a deep connection between China’s history, culture, and its beloved native felines."),
    "Dwelf": ("The Dwelf is one of the most visually distinctive cat breeds, combining the short legs of the Munchkin, the hairlessness of the Sphynx, and the curled ears of the American Curl. The result is a small, elf-like cat with a muscular build, large eyes, and a personality as unique as its appearance. Dwelfs are affectionate, intelligent, and curious, thriving on human attention and affection. Despite their short legs, they are active climbers and playful explorers. They require regular bathing due to their lack of fur, and their curled ears must be cleaned gently to prevent wax buildup. Dwelfs are incredibly social and dislike being left alone, often following their owners throughout the house. They combine the best of multiple breeds—playfulness, loyalty, and a striking look—into a loving and intelligent pet that turns heads everywhere they go."),
    "European Shorthair": ("The European Shorthair is one of Europe’s oldest and most natural cat breeds, descended from domestic cats brought by the Romans. It is especially common in Scandinavia and Northern Europe. These cats are medium-sized with muscular bodies, round heads, and short, dense coats that come in many colors and patterns. They are adaptable, intelligent, and known for their balanced temperament—neither too independent nor overly demanding. European Shorthairs make excellent family pets thanks to their affectionate but calm demeanor. They’re strong hunters with sharp instincts, a legacy of their farm cat ancestry. The breed requires little grooming and is known for its health and hardiness. Their friendly, steady personality and classic good looks have made them beloved companions across Europe for centuries, embodying the image of the quintessential domestic cat."),
    "Foldex": ("The Foldex is a rare Canadian breed that combines traits from the Scottish Fold and the Exotic Shorthair. Recognized for its rounded face, short nose, and folded ears, it has a teddy bear-like appearance. Foldex cats are medium-sized with plush, dense coats and large, expressive eyes that enhance their sweet, curious look. They are affectionate, calm, and sociable, thriving in peaceful household environments. Foldex cats love being near their humans and enjoy gentle playtime but are not overly active. Their easygoing temperament makes them ideal for families and individuals alike. They require minimal grooming, though regular ear care is necessary due to their folded ears. Despite their rarity, Foldex cats are cherished for their charming mix of playfulness, affection, and unique appearance—capturing the hearts of those who meet them."),
    "German Rex": ("The German Rex is one of the earliest curly-coated cat breeds, originating in Germany during the 1950s. These cats are medium-sized with soft, wavy fur that feels like velvet to the touch. Their short, dense coat results from a natural genetic mutation. German Rexes are friendly, outgoing, and affectionate, often compared to dogs for their loyalty and desire for companionship. They love to play, climb, and follow their owners around the house. Their intelligence and curiosity make them quick learners who adapt easily to new situations. The breed is known for its bright, expressive eyes and elegant build. Despite their regal appearance, they are gentle, cuddly, and family-oriented. Regular grooming is minimal, as their fur doesn’t mat easily. The German Rex remains a rare but beloved breed among cat enthusiasts who appreciate its combination of beauty, energy, and warmth."),
    "Highlander": ("The Highlander cat is a striking hybrid breed developed from the Desert Lynx and Jungle Curl breeds to create a domestic cat with a wild, exotic appearance. Recognizable by its muscular build, curled ears, and bobbed tail, the Highlander exudes a powerful presence. Despite their wild looks, Highlanders are gentle, affectionate, and highly social. They form strong bonds with their families and love interactive play. Their short or semi-long coats come in various colors and patterns, often with spots or marbling reminiscent of wildcats. They are intelligent, energetic, and love puzzles, climbing, and exploration. The Highlander thrives in active households and enjoys being part of daily routines. Their combination of wild aesthetics and affectionate temperament makes them both captivating and loving companions."),
    "Kinkalow": ("The Kinkalow is a rare hybrid breed that combines the short legs of the Munchkin with the curled ears of the American Curl. The result is a small, low-to-the-ground cat with a whimsical, almost cartoon-like appearance. Despite their unusual look, Kinkalows are agile, playful, and full of energy. They have medium-length bodies, rounded heads, and large, expressive eyes that give them a permanently curious expression. Kinkalows are affectionate and thrive on human attention, often following their owners from room to room. They are intelligent, easy to train, and love playing with toys or learning tricks. Their gentle and social nature makes them excellent companions for families and other pets. Their coat can be short or semi-long and appears in a wide range of colors. Kinkalows are rare but beloved for their mix of charm, affection, and personality, proving that small stature doesn’t limit big hearts."),
    "Kanaani": ("The Kanaani cat is a rare and exotic breed developed in Israel by crossing African wildcats (Felis lybica) with domestic cats. It was created to preserve the natural beauty and genetics of the region’s wild feline population while ensuring a manageable temperament. Kanaani cats are medium to large in size, muscular, and athletic, with short coats patterned in distinctive spots and stripes. Their wild ancestry gives them striking green eyes and a graceful, alert posture. Kanaanis are intelligent, energetic, and independent but can form deep bonds with their owners. They require plenty of stimulation and space to roam, making them better suited to experienced cat owners. Despite their wild origins, they are affectionate and playful in familiar environments. The Kanaani symbolizes a bridge between the wild and domestic, blending natural heritage with companionship."),
    "Karelian Bobtail": ("The Karelian Bobtail is a rare natural breed from the Karelia region between Finland and Russia. It is known for its distinct pom-pom-like tail, which ranges from 4 to 13 cm in length and can curl or kink naturally. These cats have medium-sized, muscular bodies with semi-long or short coats that are dense and weather-resistant—perfect for the cold northern climate. Karelian Bobtails are intelligent, adaptable, and affectionate. They bond strongly with their families and are excellent hunters and climbers. Their playful, curious nature makes them wonderful companions for active households. Despite their strong instincts, they’re gentle with people and other pets. Their unique appearance, hardy constitution, and loving temperament make them a hidden gem among rare European breeds, perfectly embodying the spirit of the northern wilderness."),
    "Korean Bobtail": ("The Korean Bobtail is an ancient natural breed from Korea, easily recognized by its signature pom-pom tail. Each Korean Bobtail’s tail is unique in shape and length, often curled or kinked, making no two exactly alike. These medium-sized cats have athletic bodies, long legs, and soft coats that can be either short or semi-long, coming in many colors and patterns. Known for their intelligence and playful spirit, Korean Bobtails are affectionate companions who love interacting with their humans. They are highly vocal and communicate with a wide variety of chirps and trills. Their alertness and agility reveal their historical role as skilled hunters of rodents and pests. Today, they are beloved family pets, celebrated for their cheerful personalities and loyal nature. The Korean Bobtail’s rich cultural history and lively temperament make it one of Asia’s most endearing native cat breeds."),
    "Lambkin": ("The Lambkin, also called the Nanus Rex, is a rare dwarf cat breed created by crossing the Munchkin and the Selkirk Rex. This combination results in a small cat with short legs and a soft, curly coat that feels like lamb’s wool—hence the name. Lambkins are affectionate, gentle, and intelligent. They enjoy attention and adapt well to apartment living. Their playful nature and endearing appearance make them excellent companions for families and singles alike. Despite their small size, Lambkins are active climbers and explorers, showing impressive agility. They require moderate grooming to maintain their curly coats, which come in a wide range of colors. Because they are a newer and experimental breed, Lambkins are rare and bred selectively. Their unique mix of cuddliness, charm, and compact build makes them a delightful and loving addition to any home."),
    "Mekong Bobtail": ("The Mekong Bobtail, originally from Southeast Asia and named after the Mekong River, is a natural breed recognized for its short, kinked tail and elegant appearance. Often compared to the Siamese due to its color-point pattern and blue eyes, the Mekong Bobtail has a distinctively calm and friendly personality. They are medium-sized with sleek, muscular bodies and glossy coats. Known for their loyalty and intelligence, these cats often form strong attachments to one or two family members and can even be trained to walk on a leash. The breed has an affectionate and gentle nature, making it ideal for families and multi-pet households. Their short tails, which can curve or form small knots, give them a unique charm. Revered as temple cats in parts of Asia, Mekong Bobtails symbolize companionship, harmony, and devotion."),
    "Minuet": ("The Minuet, also known as the Napoleon, is a hybrid breed created by crossing the Persian and Munchkin. It combines the short legs of the Munchkin with the round face and long, plush coat of the Persian, producing a cat that is both adorable and regal. Minuets are small to medium-sized, with large round eyes, short muzzles, and affectionate personalities. They are gentle, sociable, and enjoy spending time with their human companions. Their calm temperament and love of affection make them perfect lap cats. Despite their short stature, they are playful and curious, enjoying gentle games and interaction. Their luxurious coats require regular grooming to prevent matting. Minuets embody the best of both worlds: the elegance and sweetness of the Persian, and the playful curiosity of the Munchkin. They are affectionate, adaptable, and utterly captivating companions."),
    "Neva Masquerade": ("The Neva Masquerade is a color-point variation of the Siberian cat, originating from Russia near the Neva River—hence its name. These cats share the same strong build and luxurious semi-long coat as the Siberian but feature striking blue eyes and color-point markings similar to those of Siamese cats. Neva Masquerades are intelligent, loyal, and affectionate, known for forming deep bonds with their families. They are playful, curious, and enjoy exploring, often displaying dog-like loyalty by following their owners around. Their thick triple coat protects them from cold weather, and they are relatively low-allergen, making them suitable for some allergy sufferers. They are calm but love occasional bursts of energy, making them ideal for interactive play. The Neva Masquerade combines beauty, strength, and devotion, embodying the spirit of Russian nobility and the warmth of a true companion."),
    "Ojos Azules": ("The Ojos Azules, meaning “blue eyes” in Spanish, is one of the rarest cat breeds in the world. Originating in New Mexico in the 1980s, the breed is known for its mesmerizing deep-blue eyes, which appear regardless of coat color. Unlike Siamese cats, their blue eyes occur even in cats with dark or patterned coats. Ojos Azules cats are medium-sized, with short or semi-long coats and elegant bodies. They are friendly, affectionate, and intelligent, forming close bonds with their families. They are also playful and sociable, thriving in interactive households. However, breeding them is challenging, as the blue-eye gene can cause health issues when inherited in pairs. Despite this, Ojos Azules remain prized for their unique beauty and rarity. They represent an extraordinary example of natural genetic wonder and feline elegance."),
    "Oriental Bicolor": ("The Oriental Bicolor is a variant of the Oriental Shorthair, developed by introducing white spotting into the breed. These cats have sleek, muscular bodies, large ears, and almond-shaped eyes that can be green, blue, or odd-colored. Their short, fine coats come in a dazzling variety of colors and patterns, often featuring bold contrasts between white and another color. Oriental Bicolors are affectionate, outgoing, and highly social. They love being around people and often engage in conversation with soft, melodic voices. Intelligent and curious, they enjoy climbing, playing, and being involved in everything their humans do. Their lively and loving temperament makes them perfect companions for families and other pets. With their sophisticated appearance and extroverted personalities, Oriental Bicolors embody elegance, energy, and charm in every stride."),
    "Peterbald": ("The Peterbald is a unique Russian breed that originated in Saint Petersburg in the 1990s from a cross between the Donskoy and Oriental Shorthair. The breed is known for its elegant, elongated body, large ears, and almond-shaped eyes. Peterbalds can range from completely hairless to having a fine, peach-fuzz-like coat or short velvety fur. They are affectionate, social, and intelligent, often described as “extroverts in cat form.” Peterbalds bond closely with their humans, preferring to be involved in daily activities. Their friendly and curious nature makes them excellent companions for families and other pets. Due to their lack of fur, they need regular skin care and warmth. Peterbalds are graceful, affectionate, and remarkably intelligent, combining the exotic appearance of the Donskoy with the refinement and personality of the Oriental."),
    "Raas": ("The Raas cat, also known as the Busok, hails from Indonesia’s Raas Island and is considered one of the rarest and most mysterious natural cat breeds. With a muscular build, strong legs, and a wedge-shaped head, the Raas exudes a wild, almost panther-like presence. Their coats are short and dense, often appearing in solid blue or grayish tones, though other colors exist. The Raas is known for its intelligence, independence, and loyalty—traits that make it an exceptional yet sometimes challenging companion. They form strong bonds with their primary caretakers but can be cautious or aloof with strangers. Historically, these cats were regarded as sacred protectors and were rarely allowed to leave the island, adding to their mystique. Today, conservationists and enthusiasts work to preserve the breed’s purity. The Raas is a living symbol of Indonesia’s natural beauty and a captivating reminder of cats’ ancient island origins."),
    "Suphalak": ("The Suphalak is a rare and ancient Thai breed, known in its homeland for its shimmering copper-colored coat and deep golden eyes. It has been mentioned in centuries-old manuscripts as a symbol of wealth, beauty, and good fortune. The Suphalak’s short, smooth coat shines with a reddish-brown hue, often compared to freshly polished copper or chestnut. This elegant cat is affectionate, loyal, and intelligent, forming deep emotional connections with its family. Like its Thai relatives—the Korat and the Siamese—it tends to be vocal and social, often “talking” to its humans. Suphalaks are active but graceful, preferring gentle play and close companionship. Their calm yet inquisitive personalities make them excellent family pets. Rare outside of Thailand, they are considered living treasures, embodying centuries of cultural reverence and feline grace."),
    "Thai": ("The Thai cat, sometimes called the Traditional or Old-Style Siamese, is the original form of the Siamese breed before modern breeding refined it into a more slender type. Thais are medium-sized cats with rounded heads, vivid blue almond-shaped eyes, and classic point coloration. They are affectionate, intelligent, and famously vocal, expressing their emotions through an impressive range of sounds. Unlike their more angular modern relatives, Thais have a softer, more natural build and a gentle demeanor. They thrive on companionship, forming strong attachments to their humans and often following them everywhere. Their playful yet calm nature makes them ideal family pets. Thais love interactive play and social engagement but are equally happy curling up beside their owners. Their beauty, warmth, and old-world charm preserve the original spirit of one of the world’s most beloved cat breeds."),
    "Ukrainian Levkoy": ("The Ukrainian Levkoy is a distinctive and modern breed developed in Ukraine by crossing the Donskoy (a hairless breed) with the Scottish Fold. It is known for its unique appearance—hairless or nearly hairless skin, large folded ears, and a sleek, angular body. Despite their alien-like look, Levkoys are affectionate, intelligent, and deeply social. They enjoy being near their humans and often seek out warmth and contact. Their personalities are playful, curious, and friendly, making them wonderful companions for families and other pets. The breed’s exposed skin requires special care to avoid dryness and sunburn, but their loving nature easily outweighs the maintenance. The Ukrainian Levkoy’s combination of exotic looks, charm, and gentle spirit makes it a captivating example of modern feline breeding innovation."),
    "York  Chocolate": ("The York Chocolate cat is an American breed that originated in the 1980s from a barn cat in New York State. Named for its rich, glossy chocolate-colored coat, this medium-to-large cat has a semi-long, silky coat and a long, bushy tail. Their eyes, typically golden or hazel, glow warmly against their dark fur. York Chocolates are affectionate, loyal, and intelligent cats who love to follow their owners around and participate in daily life. They are playful but not hyperactive, preferring calm companionship and quiet affection. They are also known for being excellent mousers and for their adaptability to both indoor and rural living. Their grooming needs are moderate, and they maintain a tidy appearance. The York Chocolate’s combination of beauty, grace, and devotion makes it a hidden gem among American cat breeds.")
}

cat_cost = {
    "Siamese": "$500 to $2,800",
    "Persian": "$1,200 to $5,000",
    "Tuxedo": "$500 to $2,000",
    "Orange": "$500 to $2,500",
    "Calico": "$2,500 to $4,700",
    "Russian Blue": "$500 to $3,000",
    "Black Cat": "$1,000 to $3,000"

}

image_map = {
    "Abyssinian": "Abyssinian.jpg",
    "Aphrodite Giant": "Aphrodite Giant.jpg",
    "Asian": "Asian.jpg",
    "Australian Mist": "Australian Mist.jpg",
    "Bambino": "Bambino.jpg",
    "Aegean": "Aegean.jpg",
    "Arabian Mau": "Arabian Mau.jpg",
    "Asian Semi-longhair": "Asian Semi-longhair.jpg",
    "Brazilian Shorthair": "Brazilian Shorthair.jpg",
    "Chantilly-Tiffany": "Chantilly-Tiffany.jpg",
    "Californian Spangled": "Californian Spangled.jpg",
    "Cyprus": "Cyprus.jpg",
    "Khao Manee": "Khao Manee.jpg",
    "Manx": "Manx.jpg",
    "Munchkin": "Munchkin.jpg",
    "Nebelung": "Nebelung.jpg",
    "Norwegian Forest Cat": "Norwegian Forest Cat.jpg",
    "Ocicat": "Ocicat.jpg",
    "Oriental Shorthair": "Oriental Shorthair.jpg",
    "Pixie-bob": "Pixie-bob.jpg",
    "Ragdoll": "Ragdoll.jpg",
    "Savannah": "Savannah.jpg",
    "Scottish Fold": "Scottish Fold.jpg",
    "Selkirk Rex": "Selkirk Rex.jpg",
    "Scottish Straight": "Scottish Straight.jpg",
    "Siberian": "Siberian.png",
    "Serengeti": "Serengeti.jpg",
    "Snowshoe": "Snowshoe.jpg",
    "Singapura": "Singapura.jpg",
    "Somali": "Somali.jpg",
    "Sphynx": "Sphynx.jpg",
    "Tonkinese": "Tonkinese.jpg",
    "Toyger": "Toyger.jpg",
    "Turkish Angora": "Turkish Angora.jpg",
    "Turkish Van": "Turkish Van.jpg",
    "American Bobtail": "American Bobtail.jpg",
    "American Curl": "American Curl.jpg",
    "American Shorthair": "American Shorthair.jpg",
    "American Wirehair": "American Wirehair.jpg",
    "Balinese": "Balinese.jpg",
    "Bengal": "Bengal.jpg",
    "Birman": "Birman.jpg",
    "Black Cat": "Black Cat.jpeg",
    "Bombay": "Bombay.jpg",
    "British Shorthair": "British Shorthair.jpg",
    "Burmese": "Burmese.jpg",
    "Burmilla": "Burmilla.jpg",
    "Calico": "Calico.JPG",
    "Chartreux": "Chartreux.jpg",
    "Chausie": "Chausie.jpg",
    "Cheetoh": "Cheetoh.jpg",
    "Colorpoint Shorthair": "Colorpoint Shorthair.jpg",
    "Cornish Rex": "Cornish Rex.jpg",
    "Cymric": "Cymric.jpg",
    "Devon Rex": "Devon Rex.jpg",
    "Donskoy": "Donskoy.jpg",
    "Dragon Li": "Dragon Li.jpg",
    "Dwelf": "Dwelf.jpg",
    "Egyptian Mau": "Egyptian Mau.jpg",
    "European Shorthair": "European Shorthair.jpg",
    "Exotic Shorthair": "Exotic Shorthair.jpg",
    "Foldex": "Foldex.jpg",
    "German Rex": "German Rex.jpg",
    "Havana Brown": "Havana Brown.jpg",
    "Highlander": "Highlander.jpg",
    "Himalayan": "Himalayan.jpg",
    "Japanese Bobtail": "Japanese Bobtail.jpg",
    "Javanese": "Javanese.jpg",
    "Kanaani": "Kanaani.jpg",
    "Karelian Bobtail": "Karelian Bobtail.jpg",
    "Khao Mane": "Khao Mane.jpg",
    "Kinkalow": "Kinkalow.jpg",
    "Korat": "Korat.jpg",
    "Korean Bobtail": "Korean Bobtail.jpg",
    "Korn Ja": "Korn Ja.jpg",
    "Kurilian Bobtail": "Kurilian Bobtail.jpg",
    "LaPerm": "LaPerm.jpg",
    "Lambkin": "Lambkin.jpg",
    "Lykoi": "Lykoi.jpg",
    "Maine Coon": "Maine Coon.jpg",
    "Mekong Bobtail": "Mekong Bobtail.jpg",
    "Minuet": "Minuet.jpg",
    "Minskin": "Minskin.jpg",
    "Neva Masquerade": "Neva Masquerade.jpg",
    "Ojos Azules": "Ojos Azules.jpg",
    "Orange": "Orange.jpg",
    "Oriental Bicolor": "Oriental Bicolor.jpg",
    "Oriental Longhair": "Oriental Longhair.jpg",
    "Persian": "Persian.jpg",
    "Peterbald": "Peterbald.jpg",
    "Raas": "Raas.jpg",
    "Ragamuffin": "Ragamuffin.jpg",
    "Russian Black": "Russian Black.jpg",
    "Russian Blue": "RussianBlue.jpg",
    "Russian Tabby": "Russian Tabby.jpg",
    "Russian White": "Russian White.jpg",
    "Sam Sawet": "Sam Sawet.jpg",
    "Siamese": "Siamese.jpg",
    "Sokoke": "Sokoke.jpg",
    "Suphalak": "Suphalak.jpg",
    "Thai": "Thai.jpg",
    "Tuxedo": "Tuxedo.jpg",
    "Ukrainian Levkoy": "Ukrainian Levkoy.jpg",
    "York Chocolate": "York Chocolate.jpg"
}
# Use an absolute path for the image folder so file lookups work regardless of cwd
IMAGE_FOLDER = os.path.join(os.path.dirname(__file__), "CatPhotosforPython")

# Optional: load image_map overrides from a JSON file (useful to auto-sync filenames)
import json
try:
    AUTOGEN_MAP_PATH = os.path.join(os.path.dirname(__file__), 'image_map.json')
    if os.path.exists(AUTOGEN_MAP_PATH):
        with open(AUTOGEN_MAP_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if isinstance(data, dict):
                # update/override entries from the hard-coded image_map
                image_map.update(data)
                print(f"Loaded image_map overrides from {AUTOGEN_MAP_PATH}")
except Exception as e:
    print(f"Warning: failed to load image_map.json: {e}")

# --- Original CLI helper functions (kept mostly unchanged) ---
def initialization():
    stayPawsome = "y"
    return stayPawsome


def show_cat_image(breed):
    """Tries to open the breed image (PIL) or prints the path if PIL not available."""
    filename = image_map.get(breed)
    if not filename:
        print("No image available for this breed.")
        return False

    image_path = os.path.join(IMAGE_FOLDER, filename)
    if not os.path.exists(image_path):
        print(f"Image not found for {breed}. Expected at: {image_path}")
        return False

    if PIL_AVAILABLE:
        try:
            img = Image.open(image_path)
            img.show()
            return True
        except Exception as e:
            print(f"Failed to open image: {e}")
            print(f"Image is at: {image_path}")
            return False
    else:
        print(f"PIL not installed. Image is located at: {image_path}")
        return False


def iCat():
    iBreed = input("Enter one of these cat breeds to learn more about them (Siamese, Persian, Tuxedo, Orange, "
                   "Calico, Russian Blue, Black Cat): ")
    return iBreed


def get_cat_info(breed):
    return cat_info.get(breed)


def catInfo1(iBreed):
    info = get_cat_info(iBreed)
    if info:
        print(info)
        return info
    else:
        print("Please select one of the listed cat breeds or type the breed name correctly as listed.")
        return None


def iCatCost():
    iCost = input("Which cat would you like to know the cost of if you were to purchase it from a Breeder (Siamese, Persian, Tuxedo, "
                  "Orange, Calico, Russian Blue, Black Cat): ")
    return iCost


def get_cat_cost(breed):
    return cat_cost.get(breed)


def catInfo2(iCost):
    cost = get_cat_cost(iCost)
    if cost:
        print(f"{iCost} cats can cost anywhere from {cost} depending on the breeder and the lineage of the cat.")
        return cost
    else:
        print("Please select one of the listed cat breeds or type the breed name correctly as listed.")
        return None


def catEssentials():
    while True:
        try:
            iEssentialSpending = float(input("How much do you spend on cat essentials per month (food, litter, toys, etc.): "))
            return iEssentialSpending
        except ValueError:
            print("Please enter a valid number.")


def essentialSpending(iEssentialSpending):
    if iEssentialSpending < 20:
        result = "You are not financially fit to own a cat. Save up money or get a new job."
    elif 20 <= iEssentialSpending < 40:
        result = "You have almost enough to cover most bare essentials but I would wait a little while longer."
    elif 40 <= iEssentialSpending < 200:
        result = "Alright! You have enough to afford the base essentials and some toys and treats as well."
    elif iEssentialSpending >= 200:
        result = "Well if you can afford this many essentials and non essentials you should buy another cat!"
    else:
        result = "Please enter a valid number."
    print(result)
    return result


def catQuiz():
    print("Welcome to the Ultimate Cat Breed Personality Quiz!")
    print("----------------------------------------------------")
    print("Answer the following questions with 'y' for yes or 'n' for no.\n")

    questions = {
        "loves_attention": "Do you love being the center of attention?",
        "very_active": "Do you enjoy being active and going on adventures?",
        "prefers_independence": "Do you value your independence over social time?",
        "enjoys_luxury": "Do you enjoy luxurious or elegant things?",
        "likes_outdoors": "Do you like spending time outdoors?",
        "lives_in_apartment": "Do you live in a small apartment or limited space?",
        "has_allergies": "Do you have cat allergies or prefer low-shedding pets?",
        "likes_unique_looks": "Do you like unique or unusual-looking cats?",
        "has_other_pets": "Do you already have other pets at home?",
        "likes_cuddles": "Do you love to cuddle and nap with your pets?",
        "prefers_quiet": "Do you prefer quiet environments over noisy ones?",
        "travels_often": "Do you travel or move around frequently?"
    }

    answers = {}
    for key, question in questions.items():
        ans = input(question + " (y/n): ").strip().lower()
        while ans not in ["y", "n"]:
            ans = input("Please enter 'y' or 'n': ").strip().lower()
        answers[key] = ans

    result = quiz_result(answers)
    print("\n" + result)
    return result


def quiz_result(answers=None):
    # Safety check in case 'answers' is not passed
    if answers is None:
        answers = {}
    scores = {breed: 0 for breed in [
        "Abyssinian", "Aphrodite Giant", "Asian", "Australian Mist", "Bambino",
        "Aegean", "Arabian Mau", "Asian Semi-longhair", "Brazilian Shorthair", "Chantilly-Tiffany",
        "Californian Spangled", "Cyprus", "Khao Manee", "Manx", "Munchkin", "Nebelung", "Norwegian Forest Cat",
        "Ocicat", "Oriental Shorthair", "Pixie-bob", "Ragdoll", "Savannah", "Scottish Fold",
        "Selkirk Rex", "Scottish Straight", "Siberian", "Serengeti", "Snowshoe", "Singapura", "Somali",
        "Sphynx", "Tonkinese", "Toyger", "Turkish Angora", "Turkish Van", "American Bobtail", "American Curl",
        "American Shorthair", "American Wirehair", "Balinese", "Bengal", "Birman", "Black Cat", "Bombay",
        "British Shorthair", "Burmese", "Burmilla", "Calico", "Chartreux", "Chausie", "Cheetoh", "Colorpoint Shorthair",
        "Cornish Rex", "Cymric", "Devon Rex", "Donskoy", "Dragon Li", "Dwelf", "Egyptian Mau", "European Shorthair",
        "Exotic Shorthair", "Foldex", "German Rex", "Havana Brown", "Highlander", "Himalayan", "Japanese Bobtail",
        "Javanese", "Kanaani", "Karelian Bobtail", "Khao Mane", "Kinkalow", "Korat", "Korean Bobtail", "Korn Ja",
        "Kurilian Bobtail", "LaPerm", "Lambkin", "Lykoi", "Maine Coon", "Mekong Bobtail", "Minuet", "Minskin",
        "Neva Masquerade", "Ojos Azules", "Orange", "Oriental Bicolor", "Oriental Longhair", "Persian", "Peterbald",
        "Raas", "Ragamuffin", "Russian Black", "Russian Blue", "Russian Tabby", "Russian White", "Sam Sawet",
        "Siamese", "Sokoke", "Suphalak", "Thai", "Tuxedo", "Ukrainian Levkoy", "York Chocolate"
    ]}

    # Each question affects certain cat types
    if answers["loves_attention"] == "y":
        for breed in ["Siamese", "Burmese", "Tonkinese", "Sphynx", "Abyssinian"]:
            scores[breed] += 2
    else:
        for breed in ["Russian Blue", "Chartreux", "Persian", "British Shorthair", "Nebelung"]:
            scores[breed] += 2

    if answers["very_active"] == "y":
        for breed in ["Bengal", "Savannah", "Abyssinian", "Somali", "Ocicat"]:
            scores[breed] += 2
    else:
        for breed in ["Ragdoll", "Persian", "Birman", "Exotic Shorthair"]:
            scores[breed] += 2

    if answers["prefers_independence"] == "y":
        for breed in ["Russian Blue", "Turkish Van", "Maine Coon", "Norwegian Forest Cat"]:
            scores[breed] += 2

    if answers["enjoys_luxury"] == "y":
        for breed in ["Persian", "Balinese", "Himalayan", "Ragdoll", "Burmese"]:
            scores[breed] += 2

    if answers["likes_outdoors"] == "y":
        for breed in ["Norwegian Forest Cat", "Maine Coon", "Aegean", "Aphrodite Giant"]:
            scores[breed] += 2

    if answers["lives_in_apartment"] == "y":
        for breed in ["British Shorthair", "Russian Blue", "Singapura", "Burmilla"]:
            scores[breed] += 2

    if answers["has_allergies"] == "y":
        for breed in ["Sphynx", "Peterbald", "Devon Rex", "Cornish Rex"]:
            scores[breed] += 3

    if answers["likes_unique_looks"] == "y":
        for breed in ["Lykoi", "Dwelf", "Bambino", "Ukrainian Levkoy", "Scottish Fold"]:
            scores[breed] += 2

    if answers["has_other_pets"] == "y":
        for breed in ["Ragdoll", "Siberian", "Tonkinese", "Maine Coon"]:
            scores[breed] += 2

    if answers["likes_cuddles"] == "y":
        for breed in ["Ragdoll", "Birman", "Burmese", "Snowshoe", "Sphynx"]:
            scores[breed] += 2

    if answers["prefers_quiet"] == "y":
        for breed in ["Russian Blue", "Chartreux", "Persian", "Scottish Straight"]:
            scores[breed] += 2

    if answers["travels_often"] == "y":
        for breed in ["American Shorthair", "Tonkinese", "Burmese", "Munchkin"]:
            scores[breed] += 2


    # Get top scoring breed
    best_breed = max(scores, key=scores.get)

    # Breed-based messages
    descriptions = {
        "Abyssinian": "Curious, athletic, and full of life — you’re an Abyssinian! Always climbing, exploring, and ready for adventure.",
        "Aegean": "Social and sea-loving, you’re like the Aegean cat — outgoing and happiest when surrounded by people.",
        "Aphrodite Giant": "Loyal, strong, and calm — you match the Aphrodite Giant, a gentle giant with a heart of gold.",
        "Arabian Mau": "Independent yet affectionate, you’re an Arabian Mau — energetic, intelligent, and full of confidence.",
        "Asian": "Elegant and adaptable, you’re like the Asian cat — friendly, affectionate, and graceful in any crowd.",
        "Asian Semi-longhair": "Balanced and gentle, with just the right mix of playfulness and poise — the Asian Semi-longhair fits you perfectly.",
        "Australian Mist": "Cheerful and easygoing, you’re an Australian Mist — social and content to relax anywhere there’s love.",
        "American Bobtail": "Free-spirited and adventurous — you’re an American Bobtail, happiest when exploring new places.",
        "American Curl": "Creative and curious, you’re like the American Curl — always bringing joy and a touch of quirkiness wherever you go.",
        "American Shorthair": "Steady, dependable, and kind-hearted — you’re an American Shorthair, classic and loyal to the core.",
        "American Wirehair": "Unique, charming, and resilient — just like the American Wirehair, you thrive in your own special way.",
        "Balinese": "Graceful and expressive, you’re a Balinese — loving attention, conversation, and connection.",
        "Bambino": "Playful and bold, with a huge heart — you’re a Bambino, full of fun energy despite your small size.",
        "Bengal": "Wild at heart, confident, and bold — the Bengal matches your adventurous and high-energy nature.",
        "Birman": "Kind, loyal, and full of warmth — the Birman reflects your nurturing and peaceful soul.",
        "Black Cat": "Mysterious but misunderstood — you’re a Black Cat, calm, wise, and a little magical.",
        "Bombay": "Sleek, bold, and social — the Bombay mirrors your confident and magnetic charm.",
        "Brazilian Shorthair": "Adaptable and outgoing, you’re a Brazilian Shorthair — energetic and always curious about the world.",
        "British Shorthair": "Relaxed, steady, and polite — you’re the British Shorthair, calm under pressure and cozy by nature.",
        "Burmese": "Friendly, loving, and full of life — the Burmese cat fits your affectionate and playful side.",
        "Burmilla": "Charming and balanced, you’re a Burmilla — gentle, playful, and full of quiet elegance.",
        "Calico": "Vibrant, unpredictable, and bursting with personality — you’re a Calico through and through!",
        "Californian Spangled": "Stylish and adventurous — you’re the Californian Spangled, blending beauty and boldness.",
        "Chartreux": "Quiet, calm, and loyal — the Chartreux matches your thoughtful, dependable nature.",
        "Chantilly-Tiffany": "Sweet, soft-spoken, and elegant — you’re like the Chantilly-Tiffany, graceful and refined.",
        "Chausie": "Adventurous, wild, and smart — you’re a Chausie, always ready to explore something new.",
        "Cheetoh": "Energetic and confident — you’re a Cheetoh cat, playful and bursting with life.",
        "Colorpoint Shorthair": "Expressive, affectionate, and chatty — you’re a Colorpoint Shorthair, full of opinions and love.",
        "Cornish Rex": "Eccentric, lively, and endlessly fun — like the Cornish Rex, you thrive on excitement and connection.",
        "Cymric": "Calm, loyal, and family-focused — you’re a Cymric, steady and protective of your loved ones.",
        "Cyprus": "Friendly and balanced, with a calm charm — you’re like the Cyprus cat, a true all-rounder.",
        "Devon Rex": "Playful, impish, and full of mischief — you’re a Devon Rex, small in size but big in personality.",
        "Donskoy": "Brave, confident, and affectionate — the Donskoy suits your warm yet bold personality.",
        "Dragon Li": "Independent and proud — the Dragon Li reflects your strong will and quiet intelligence.",
        "Dwelf": "Adventurous and kind-hearted, with a hint of weirdness — you’re the Dwelf, a delightful mix of charm and curiosity.",
        "Egyptian Mau": "Elegant and athletic — you’re an Egyptian Mau, quick on your feet and full of mystery.",
        "European Shorthair": "Reliable, down-to-earth, and adaptable — the European Shorthair fits your grounded nature perfectly.",
        "Exotic Shorthair": "Sweet, loyal, and always up for a nap — you’re like the Exotic Shorthair, cozy and affectionate.",
        "Foldex": "Open-hearted and cheerful — the Foldex matches your friendly and loving personality.",
        "German Rex": "Clever and full of energy — you’re a German Rex, a social butterfly who never stays still.",
        "Havana Brown": "Warm, talkative, and deeply loyal — the Havana Brown reflects your affectionate and thoughtful side.",
        "Highlander": "Strong, fun-loving, and adventurous — like the Highlander, you live boldly and love fiercely.",
        "Himalayan": "Gentle and elegant, with a taste for the finer things — you’re a Himalayan at heart.",
        "Japanese Bobtail": "Creative, lively, and artistic — you’re a Japanese Bobtail, bringing joy and good luck wherever you go.",
        "Javanese": "Elegant, expressive, and social — like the Javanese, you have a voice and you’re not afraid to use it!",
        "Kanaani": "Independent yet curious — you’re the Kanaani, graceful and sharp-minded with a wild edge.",
        "Karelian Bobtail": "Brave, adaptable, and strong-willed — the Karelian Bobtail suits your confident spirit.",
        "Khao Manee": "Bright and magnetic, with striking charm — you’re a Khao Manee, dazzling everyone you meet.",
        "Khao Mane": "Lively and radiant — your energy shines just like the rare Khao Mane cat!",
        "Kinkalow": "Small but mighty — you’re a Kinkalow, curious, cheerful, and ready for adventure.",
        "Korat": "Gentle, loyal, and full of affection — you’re a Korat, loving deeply and quietly.",
        "Korean Bobtail": "Playful and kind — the Korean Bobtail fits your upbeat and easygoing personality.",
        "Korn Ja": "Relaxed, clever, and affectionate — you’re a Korn Ja, happy to blend fun with calm energy.",
        "Kurilian Bobtail": "Independent and wise — like the Kurilian Bobtail, you find peace in nature and strength in solitude.",
        "LaPerm": "Creative, fun-loving, and spontaneous — the LaPerm reflects your unique and free-spirited personality.",
        "Lambkin": "Sweet, quirky, and full of surprises — you’re a Lambkin, charming and gentle with a touch of whimsy.",
        "Lykoi": "Mysterious and bold — the Lykoi fits your fearless, unconventional, and curious soul.",
        "Maine Coon": "Big-hearted, social, and brave — you’re a Maine Coon, the gentle giant who wins everyone over.",
        "Manx": "Steady, loyal, and home-focused — you’re a Manx, happiest with family close by.",
        "Mekong Bobtail": "Graceful and playful — the Mekong Bobtail mirrors your calm yet curious spirit.",
        "Minuet": "Polite, sweet, and tidy — you’re a Minuet, full of quiet charm and balance.",
        "Minskin": "Tiny but unstoppable — the Minskin matches your spunky and determined energy.",
        "Munchkin": "Fun, quirky, and unstoppable — short legs, big dreams, and endless enthusiasm!",
        "Nebelung": "Soft-spoken, mysterious, and deeply loyal — the Nebelung reflects your poetic side.",
        "Neva Masquerade": "Elegant and affectionate — you’re a Neva Masquerade, social yet serene.",
        "Norwegian Forest Cat": "Adventurous and regal — you thrive like the Norwegian Forest Cat, exploring and loving freely.",
        "Ocicat": "Confident and bold — the Ocicat suits your outgoing, fearless personality.",
        "Ojos Azules": "Unique and captivating — you’re an Ojos Azules, rare and full of quiet beauty.",
        "Orange": "Bright, bold, and warm-hearted — you’re the life of the party, just like an Orange cat.",
        "Oriental Bicolor": "Expressive, lively, and full of color — you’re an Oriental Bicolor, bursting with personality.",
        "Oriental Longhair": "Elegant yet talkative — you’re an Oriental Longhair, graceful but never shy.",
        "Oriental Shorthair": "Charming, dramatic, and clever — the Oriental Shorthair fits your expressive nature.",
        "Persian": "Refined, peaceful, and indulgent — you’re a Persian, living life at your own soft-pawed pace.",
        "Peterbald": "Stylish, affectionate, and confident — the Peterbald mirrors your fearless originality.",
        "Pixie-bob": "Adventurous, loyal, and down-to-earth — you’re a Pixie-bob, fun-loving with a wild streak.",
        "Raas": "Independent and observant — the Raas cat fits your cool, collected demeanor.",
        "Ragamuffin": "Gentle, trusting, and endlessly affectionate — you’re a Ragamuffin, full of heart.",
        "Ragdoll": "Loving, laid-back, and devoted — like the Ragdoll, you melt into every friendship.",
        "Russian Black": "Calm and confident — the Russian Black reflects your grounded elegance.",
        "Russian Blue": "Composed, loyal, and introspective — you’re a Russian Blue, graceful and wise.",
        "Russian Tabby": "Balanced, friendly, and reliable — you’re a Russian Tabby, steady with a curious spark.",
        "Russian White": "Pure-hearted, calm, and kind — you’re a Russian White, peaceful and gentle in nature.",
        "Sam Sawet": "Balanced and kind-hearted — the Sam Sawet mirrors your warm, calm, and friendly energy.",
        "Savannah": "Wild, daring, and adventurous — you’re a Savannah, bold enough to take on the world.",
        "Scottish Fold": "Charming, loyal, and calm — like the Scottish Fold, you bring peace and cuteness wherever you go.",
        "Scottish Straight": "Gentle, dependable, and balanced — you’re a Scottish Straight, easygoing and trustworthy.",
        "Selkirk Rex": "Funny, patient, and a little silly — the Selkirk Rex fits your playful yet relaxed vibe.",
        "Serengeti": "Adventurous and elegant — you’re a Serengeti cat, graceful and full of wanderlust.",
        "Siamese": "Vocal, social, and passionate — you’re a Siamese, expressive and deeply connected to your friends.",
        "Siberian": "Strong, kind, and reliable — you’re a Siberian, full of love and loyalty.",
        "Singapura": "Small but mighty — you’re a Singapura, bright, curious, and full of life.",
        "Snowshoe": "Sweet and affectionate — the Snowshoe fits your nurturing, easygoing personality.",
        "Sokoke": "Independent, clever, and thoughtful — you’re a Sokoke, calm but always observant.",
        "Somali": "Energetic, radiant, and full of adventure — you’re a Somali, always chasing the next exciting thing.",
        "Sphynx": "Confident, friendly, and warm-hearted — like the Sphynx, you love affection and attention.",
        "Suphalak": "Refined, kind, and thoughtful — the Suphalak reflects your gentle strength and intelligence.",
        "Thai": "Romantic and affectionate — you’re a Thai cat, loving and deeply connected to those you care for.",
        "Tonkinese": "Sociable, fun, and affectionate — the Tonkinese matches your open and lively heart.",
        "Toyger": "Bold, unique, and outgoing — you’re a Toyger, confident with a wild spark.",
        "Turkish Angora": "Graceful, intelligent, and devoted — you’re a Turkish Angora, elegant yet full of play.",
        "Turkish Van": "Adventurous and water-loving — you’re a Turkish Van, brave and free-spirited.",
        "Tuxedo": "Witty, confident, and charming — you’re a Tuxedo cat, classy with a playful edge.",
        "Ukrainian Levkoy": "Creative, curious, and a little eccentric — you’re a Ukrainian Levkoy, beautifully unique.",
        "York Chocolate": "Sweet, affectionate, and loyal — you’re a York Chocolate, full of warmth and quiet joy."
    }

    if best_breed in descriptions:
        return f"You are a {best_breed} person! {descriptions[best_breed]}"
    else:
        return f"You are a {best_breed} person! A one-of-a-kind match."


# --- Original interactive main preserved ---
def main():
    stayPawsome = initialization()
    while stayPawsome == "y":
        iBreed = iCat()
        print("-------------------------------------------------------------")
        catInfo1(iBreed)
        show_cat_image(iBreed)
        print("-------------------------------------------------------------")
        iCost = iCatCost()
        print("-------------------------------------------------------------")
        catInfo2(iCost)
        print("-------------------------------------------------------------")
        iEssentialSpending = catEssentials()
        print("-------------------------------------------------------------")
        essentialSpending(iEssentialSpending)
        print("-------------------------------------------------------------")
        catQuiz()
        print("-------------------------------------------------------------")
        quiz_result()
        stayPawsome = input("Would you like to learn about another cat breed? (y/n): ").lower()
        print("-------------------------------------------------------------")
    print("Thank you for using the Cat Breed Information Program! Have a pawsome day!")


# --- Optional Flask server to reuse the same logic from a web frontend ---
def run_server(host="127.0.0.1", port=5000):
    try:
        from flask import Flask, request, jsonify, send_from_directory
    except ImportError:
        Flask = None
        request = None
        jsonify = None
        send_from_directory = None
        print("Flask is not installed. Install it with: pip install flask")
        sys.exit(1)

    app = Flask(__name__)
    # Try to enable CORS so the backend can be called directly from other origins.
    try:
        # Import flask_cors dynamically to avoid static import resolution errors in some environments.
        mod = __import__('flask_cors')
        CORS = getattr(mod, 'CORS')
        CORS(app)
    except Exception:
        # If flask-cors is not available, add a permissive after_request handler as a fallback.
        print("Optional dependency 'flask-cors' not installed. Using permissive CORS headers as a fallback.")
        @app.after_request
        def _add_cors_headers(response):
            response.headers['Access-Control-Allow-Origin'] = '*'
            response.headers['Access-Control-Allow-Methods'] = 'GET,POST,OPTIONS'
            response.headers['Access-Control-Allow-Headers'] = 'Content-Type,Authorization'
            return response

    @app.route("/breed-info", methods=["POST"])
    def breed_info_api():
        data = request.get_json(silent=True) or {}
        breed = data.get("breed", "")
        info = get_cat_info(breed)
        if not info:
            return jsonify({"error": "Breed not found."}), 404
        return jsonify({"breed": breed, "info": info})

    @app.route("/breed-cost", methods=["POST"])
    def breed_cost_api():
        data = request.get_json(silent=True) or {}
        breed = data.get("breed", "")
        cost = get_cat_cost(breed)
        if not cost:
            return jsonify({"error": "Breed not found."}), 404
        return jsonify({"breed": breed, "cost": cost})

    @app.route("/quiz", methods=["POST"])
    def quiz_api():
        data = request.get_json(silent=True) or {}

        # Determine if the payload already uses snake_case keys (full mapping)
        expected_keys = [
            'loves_attention','very_active','prefers_independence','enjoys_luxury',
            'likes_outdoors','lives_in_apartment','has_allergies','likes_unique_looks',
            'has_other_pets','likes_cuddles','prefers_quiet','travels_often'
        ]

        if isinstance(data, dict) and any(k in data for k in expected_keys):
            # ensure values are 'y' or 'n'
            answers = {k: ('y' if str(v).lower() == 'y' else 'n') for k, v in data.items() if k in expected_keys}
        else:
            # Accept camelCase compact payload or individual fields and map to snake_case
            answers = {
                'loves_attention': data.get('lovesAttention', 'n'),
                'very_active': data.get('beingActive', 'n'),
                'prefers_independence': data.get('superResponsible', 'n'),
                'enjoys_luxury': data.get('enjoysLuxury', 'n'),
                'likes_outdoors': data.get('likesOutdoors', 'n'),
                'lives_in_apartment': data.get('livesInApartment', 'n'),
                'has_allergies': data.get('hasAllergies', 'n'),
                'likes_unique_looks': data.get('likesUniqueLooks', 'n'),
                'has_other_pets': data.get('hasOtherPets', 'n'),
                'likes_cuddles': data.get('likesCuddles', 'n'),
                'prefers_quiet': data.get('prefersQuiet', 'n'),
                'travels_often': data.get('travelsOften', 'n')
            }

        # Normalize answers to 'y'/'n'
        for k in list(answers.keys()):
            answers[k] = 'y' if str(answers[k]).lower() == 'y' else 'n'

        result = quiz_result(answers)

        # Try to extract breed from result text (backend returns "You are a <Breed> person! ...")
        best_breed = None
        try:
            if isinstance(result, str) and result.lower().startswith('you are a'):
                remainder = result[9:]
                for sep in [' person', '!', '.', ',']:
                    if sep in remainder:
                        remainder = remainder.split(sep)[0]
                        break
                best_breed = remainder.strip()
        except Exception:
            best_breed = None

        return jsonify({'result': result, 'breed': best_breed})

    @app.route("/images/<breed>")
    def image_api(breed):
        # Normalize lookup to be case-insensitive and trim extra spaces
        key = (breed or '').strip().lower()
        # build a lowercase mapping once
        lower_map = {k.lower(): v for k, v in image_map.items()}
        filename = lower_map.get(key)

        # If exact mapping exists and file is present, serve it
        if filename and os.path.exists(os.path.join(IMAGE_FOLDER, filename)):
            return send_from_directory(IMAGE_FOLDER, filename)

        # Try a series of fallbacks: common extensions and small normalizations
        candidates = []
        # If we had a mapped filename, try variants of its extension
        if filename:
            base, ext = os.path.splitext(filename)
            for e in ['.png', '.jpg', '.jpeg', '.JPG', '.JPEG']:
                candidates.append(base + e)

        # Try breed-based names with common extensions (e.g., 'siberian.png')
        safe_base = key.replace(' ', ' ').strip()
        for e in ['.png', '.jpg', '.jpeg', '.JPG', '.JPEG']:
            candidates.append(safe_base + e)

        # Also try capitalized and title-case variants (matching how files were named)
        title_base = key.title()
        for e in ['.png', '.jpg', '.jpeg', '.JPG', '.JPEG']:
            candidates.append(title_base + e)

        # De-duplicate while preserving order
        seen = set()
        final_candidates = []
        for c in candidates:
            if c not in seen:
                seen.add(c)
                final_candidates.append(c)

        for cand in final_candidates:
            path = os.path.join(IMAGE_FOLDER, cand)
            if os.path.exists(path):
                return send_from_directory(IMAGE_FOLDER, cand)

        return jsonify({"error": "Image not found."}), 404

    @app.route('/health', methods=['GET'])
    def health():
        return jsonify({'status': 'ok'})

    @app.route('/breeds', methods=['GET'])
    def breeds_api():
        # return list of available breed names (from cat_info)
        breeds = sorted(list(cat_info.keys()))
        return jsonify({'breeds': breeds})

    @app.route('/essentials', methods=['POST'])
    def essentials_api():
        data = request.get_json(silent=True) or {}
        monthly = data.get('monthly')
        try:
            monthly_val = float(monthly)
        except Exception:
            return jsonify({'error': "Please provide a numeric 'monthly' value."}), 400

        # reuse the logic from essentialSpending
        result = essentialSpending(monthly_val)
        return jsonify({'monthly': monthly_val, 'result': result})

    print(f"Starting Flask server at http://{host}:{port}")
    app.run(host=host, port=port, debug=True)


# --- CLI / serve dispatcher ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MadeUpAssignment - CLI and optional server")
    parser.add_argument("--serve", dest="serve", action="store_true", help="(alias) Start the Flask server")
    parser.add_argument("--cli", dest="cli", action="store_true", help="Run the interactive CLI instead of starting the server")
    parser.add_argument("--host", default="127.0.0.1", help="Host for Flask server")
    parser.add_argument("--port", default=5000, type=int, help="Port for Flask server")
    args = parser.parse_args()
    # Start the Flask server by default. Use --cli to run the interactive mode.
    if args.cli:
        main()
    else:
        # support --serve as an explicit alias for starting the server
        run_server(host=args.host, port=args.port)
