from reportlab.pdfgen import canvas

c = canvas.Canvas("veterinary_guide.pdf")

text = c.beginText(40, 800)

# Title
text.textLine("Veterinary First Aid Guide")
text.textLine("")

# Bleeding
text.textLine("BLEEDING:")
text.textLine("- Apply firm pressure with clean cloth")
text.textLine("- Elevate injured area if possible")
text.textLine("- Do not remove embedded objects")
text.textLine("- Seek veterinary help immediately")
text.textLine("")

# Choking
text.textLine("CHOKING:")
text.textLine("- Check mouth carefully for object")
text.textLine("- Remove only if easily reachable")
text.textLine("- Do not push object deeper")
text.textLine("- Go to vet immediately")
text.textLine("")

# Burns
text.textLine("BURNS:")
text.textLine("- Cool area with clean water")
text.textLine("- Do not apply ice directly")
text.textLine("- Cover with clean cloth")
text.textLine("- Seek veterinary care")
text.textLine("")

# Poisoning
text.textLine("POISONING:")
text.textLine("- Remove access to poison")
text.textLine("- Do NOT induce vomiting unless told by vet")
text.textLine("- Watch for vomiting, seizures, drooling")
text.textLine("- Contact veterinarian immediately")
text.textLine("")

# Fractures
text.textLine("FRACTURES:")
text.textLine("- Do not move the animal unnecessarily")
text.textLine("- Support injured limb gently")
text.textLine("- Use splint only if trained")
text.textLine("- Take to vet urgently")
text.textLine("")

# Fever
text.textLine("FEVER:")
text.textLine("- Keep animal hydrated")
text.textLine("- Keep in cool, quiet place")
text.textLine("- Monitor temperature if possible")
text.textLine("- Visit veterinarian if persists")

c.drawText(text)
c.save()

print("PDF created successfully!")