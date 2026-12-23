-- ClassesMessages : affiche dans le chat les réponses du système de classes (pas de HUD pour la bêta).
local TextChatService = game:GetService("TextChatService")
local ev = game:GetService("ReplicatedStorage"):WaitForChild("Classes"):WaitForChild("Message")
ev.OnClientEvent:Connect(function(texte)
	local canal = TextChatService:WaitForChild("TextChannels", 10)
	canal = canal and canal:WaitForChild("RBXSystem", 10)
	if canal then canal:DisplaySystemMessage(texte) end
end)
