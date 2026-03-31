import React, { useState, useEffect } from 'react';
import { View, Text, ScrollView, TextInput, TouchableOpacity, StyleSheet, KeyboardAvoidingView, Platform } from 'react-native';
import api from '../config/api';

export default function ChatScreen() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const { data } = await api.get('/chat/history');
      setMessages(data.messages);
    } catch (error) {
      console.error('Failed to load chat history');
    }
  };

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMessage = { role: 'user', content: input };
    setMessages([...messages, userMessage]);
    setInput('');

    try {
      const { data } = await api.post('/chat/message', { message: input });
      setMessages(prev => [...prev, { role: 'assistant', content: data.response }]);
    } catch (error) {
      console.error('Failed to send message');
    }
  };

  return (
    <KeyboardAvoidingView 
      style={styles.container} 
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
      keyboardVerticalOffset={90}
    >
      <ScrollView style={styles.messagesContainer}>
        <View style={styles.header}>
          <Text style={styles.title}>AI Financial Advisor</Text>
          <Text style={styles.subtitle}>Ask me anything about money!</Text>
        </View>

        {messages.map((msg, idx) => (
          <View key={idx} style={[styles.messageBubble, msg.role === 'user' ? styles.userBubble : styles.aiBubble]}>
            <Text style={styles.messageText}>{msg.content}</Text>
          </View>
        ))}
      </ScrollView>

      <View style={styles.inputContainer}>
        <TextInput
          style={styles.input}
          placeholder="Ask about budgeting, saving, investing..."
          placeholderTextColor="#94A3B8"
          value={input}
          onChangeText={setInput}
          multiline
        />
        <TouchableOpacity style={styles.sendButton} onPress={sendMessage}>
          <Text style={styles.sendButtonText}>Send</Text>
        </TouchableOpacity>
      </View>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0F0F1A' },
  messagesContainer: { flex: 1 },
  header: { padding: 20, borderBottomWidth: 1, borderBottomColor: '#2A2A3E' },
  title: { fontSize: 24, fontWeight: 'bold', color: '#fff', marginBottom: 4 },
  subtitle: { fontSize: 14, color: '#94A3B8' },
  messageBubble: { maxWidth: '80%', padding: 16, borderRadius: 16, marginHorizontal: 20, marginVertical: 8 },
  userBubble: { alignSelf: 'flex-end', backgroundColor: '#4F46E5' },
  aiBubble: { alignSelf: 'flex-start', backgroundColor: '#1A1A2E' },
  messageText: { color: '#fff', fontSize: 16 },
  inputContainer: { flexDirection: 'row', padding: 16, backgroundColor: '#1A1A2E', borderTopWidth: 1, borderTopColor: '#2A2A3E' },
  input: { flex: 1, backgroundColor: '#2A2A3E', color: '#fff', padding: 12, borderRadius: 12, marginRight: 12, fontSize: 16 },
  sendButton: { backgroundColor: '#4F46E5', paddingHorizontal: 20, paddingVertical: 12, borderRadius: 12, justifyContent: 'center' },
  sendButtonText: { color: '#fff', fontWeight: '600' },
});
