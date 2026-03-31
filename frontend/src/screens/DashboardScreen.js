import React, { useEffect, useState } from 'react';
import { View, Text, ScrollView, TouchableOpacity, StyleSheet, TextInput, Modal, Alert } from 'react-native';
import { useApp } from '../context/AppContext';
import { useAuth } from '../context/AuthContext';
import api from '../config/api';

export default function DashboardScreen() {
  const { state, dispatch, fetchAll } = useApp();
  const { user } = useAuth();
  const [modalVisible, setModalVisible] = useState(false);
  const [txType, setTxType] = useState('expense');
  const [amount, setAmount] = useState('');
  const [category, setCategory] = useState('food');
  const [note, setNote] = useState('');

  useEffect(() => {
    fetchAll();
  }, []);

  const handleAddTransaction = async () => {
    try {
      const { data } = await api.post('/transactions', {
        type: txType,
        amount: parseFloat(amount),
        category,
        note,
        date: new Date().toISOString().split('T')[0]
      });
      dispatch({ type: 'ADD_TRANSACTION', payload: data.transaction });
      setModalVisible(false);
      setAmount('');
      setNote('');
      Alert.alert('Success', `Transaction added! +${data.xp_earned} XP`);
    } catch (error) {
      Alert.alert('Error', error.response?.data?.error || 'Failed to add transaction');
    }
  };

  const balance = state.transactions.reduce((acc, tx) => {
    return tx.type === 'income' ? acc + tx.amount : acc - tx.amount;
  }, 0);

  return (
    <View style={styles.container}>
      <ScrollView>
        <View style={styles.header}>
          <Text style={styles.greeting}>Hi, {user?.name}! 👋</Text>
          <View style={styles.xpBadge}>
            <Text style={styles.xpText}>{user?.xp || 0} XP</Text>
          </View>
        </View>

        <View style={styles.balanceCard}>
          <Text style={styles.balanceLabel}>Total Balance</Text>
          <Text style={styles.balanceAmount}>₹{balance.toFixed(2)}</Text>
          <Text style={styles.streakText}>🔥 {user?.streak || 0} day streak</Text>
        </View>

        <TouchableOpacity style={styles.addButton} onPress={() => setModalVisible(true)}>
          <Text style={styles.addButtonText}>+ Add Transaction</Text>
        </TouchableOpacity>

        <Text style={styles.sectionTitle}>Recent Transactions</Text>
        {state.transactions.slice(0, 10).map((tx) => (
          <View key={tx.id} style={styles.transactionItem}>
            <View>
              <Text style={styles.txCategory}>{tx.category}</Text>
              <Text style={styles.txNote}>{tx.note}</Text>
            </View>
            <Text style={[styles.txAmount, tx.type === 'income' ? styles.income : styles.expense]}>
              {tx.type === 'income' ? '+' : '-'}₹{tx.amount}
            </Text>
          </View>
        ))}
      </ScrollView>

      <Modal visible={modalVisible} animationType="slide" transparent>
        <View style={styles.modalContainer}>
          <View style={styles.modalContent}>
            <Text style={styles.modalTitle}>Add Transaction</Text>
            
            <View style={styles.typeSelector}>
              <TouchableOpacity
                style={[styles.typeButton, txType === 'expense' && styles.typeButtonActive]}
                onPress={() => setTxType('expense')}
              >
                <Text style={styles.typeButtonText}>Expense</Text>
              </TouchableOpacity>
              <TouchableOpacity
                style={[styles.typeButton, txType === 'income' && styles.typeButtonActive]}
                onPress={() => setTxType('income')}
              >
                <Text style={styles.typeButtonText}>Income</Text>
              </TouchableOpacity>
            </View>

            <TextInput
              style={styles.input}
              placeholder="Amount"
              placeholderTextColor="#94A3B8"
              value={amount}
              onChangeText={setAmount}
              keyboardType="numeric"
            />

            <TextInput
              style={styles.input}
              placeholder="Category (food, travel, shopping, etc.)"
              placeholderTextColor="#94A3B8"
              value={category}
              onChangeText={setCategory}
            />

            <TextInput
              style={styles.input}
              placeholder="Note (optional)"
              placeholderTextColor="#94A3B8"
              value={note}
              onChangeText={setNote}
            />

            <TouchableOpacity style={styles.submitButton} onPress={handleAddTransaction}>
              <Text style={styles.submitButtonText}>Add</Text>
            </TouchableOpacity>

            <TouchableOpacity onPress={() => setModalVisible(false)}>
              <Text style={styles.cancelText}>Cancel</Text>
            </TouchableOpacity>
          </View>
        </View>
      </Modal>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0F0F1A' },
  header: { flexDirection: 'row', justifyContent: 'space-between', padding: 20, alignItems: 'center' },
  greeting: { fontSize: 24, fontWeight: 'bold', color: '#fff' },
  xpBadge: { backgroundColor: '#4F46E5', paddingHorizontal: 12, paddingVertical: 6, borderRadius: 20 },
  xpText: { color: '#fff', fontWeight: '600' },
  balanceCard: { backgroundColor: '#1A1A2E', margin: 20, padding: 24, borderRadius: 16 },
  balanceLabel: { color: '#94A3B8', fontSize: 14 },
  balanceAmount: { color: '#fff', fontSize: 36, fontWeight: 'bold', marginVertical: 8 },
  streakText: { color: '#22C55E', fontSize: 14 },
  addButton: { backgroundColor: '#4F46E5', margin: 20, padding: 16, borderRadius: 12, alignItems: 'center' },
  addButtonText: { color: '#fff', fontSize: 16, fontWeight: '600' },
  sectionTitle: { color: '#fff', fontSize: 18, fontWeight: '600', paddingHorizontal: 20, marginBottom: 12 },
  transactionItem: { backgroundColor: '#1A1A2E', marginHorizontal: 20, marginBottom: 12, padding: 16, borderRadius: 12, flexDirection: 'row', justifyContent: 'space-between' },
  txCategory: { color: '#fff', fontSize: 16, fontWeight: '600', textTransform: 'capitalize' },
  txNote: { color: '#94A3B8', fontSize: 14, marginTop: 4 },
  txAmount: { fontSize: 18, fontWeight: 'bold' },
  income: { color: '#22C55E' },
  expense: { color: '#EF4444' },
  modalContainer: { flex: 1, backgroundColor: 'rgba(0,0,0,0.8)', justifyContent: 'flex-end' },
  modalContent: { backgroundColor: '#1A1A2E', borderTopLeftRadius: 24, borderTopRightRadius: 24, padding: 24 },
  modalTitle: { color: '#fff', fontSize: 24, fontWeight: 'bold', marginBottom: 20 },
  typeSelector: { flexDirection: 'row', gap: 12, marginBottom: 16 },
  typeButton: { flex: 1, padding: 12, borderRadius: 8, backgroundColor: '#2A2A3E', alignItems: 'center' },
  typeButtonActive: { backgroundColor: '#4F46E5' },
  typeButtonText: { color: '#fff', fontWeight: '600' },
  input: { backgroundColor: '#2A2A3E', color: '#fff', padding: 16, borderRadius: 12, marginBottom: 16, fontSize: 16 },
  submitButton: { backgroundColor: '#4F46E5', padding: 16, borderRadius: 12, alignItems: 'center', marginBottom: 12 },
  submitButtonText: { color: '#fff', fontSize: 16, fontWeight: '600' },
  cancelText: { color: '#94A3B8', textAlign: 'center', fontSize: 14 },
});
