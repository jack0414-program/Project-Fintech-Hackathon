import React, { createContext, useContext, useReducer } from 'react';
import api from '../config/api';

const AppContext = createContext(null);

const initialState = {
  transactions: [],
  goals: [],
  profile: { xp: 0, streak: 0, badges: [] },
  loading: false,
};

function reducer(state, action) {
  switch (action.type) {
    case 'SET_TRANSACTIONS':
      return { ...state, transactions: action.payload };
    case 'ADD_TRANSACTION':
      return { ...state, transactions: [action.payload, ...state.transactions] };
    case 'SET_GOALS':
      return { ...state, goals: action.payload };
    case 'ADD_GOAL':
      return { ...state, goals: [...state.goals, action.payload] };
    case 'UPDATE_GOAL':
      return {
        ...state,
        goals: state.goals.map(g => g.id === action.payload.id ? action.payload : g),
      };
    case 'SET_PROFILE':
      return { ...state, profile: action.payload };
    case 'SET_LOADING':
      return { ...state, loading: action.payload };
    default:
      return state;
  }
}

export function AppProvider({ children }) {
  const [state, dispatch] = useReducer(reducer, initialState);

  const fetchAll = async () => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      const [txRes, goalRes, profileRes] = await Promise.all([
        api.get('/transactions'),
        api.get('/goals'),
        api.get('/profile'),
      ]);
      dispatch({ type: 'SET_TRANSACTIONS', payload: txRes.data.transactions });
      dispatch({ type: 'SET_GOALS', payload: goalRes.data.goals });
      dispatch({ type: 'SET_PROFILE', payload: profileRes.data });
    } finally {
      dispatch({ type: 'SET_LOADING', payload: false });
    }
  };

  return (
    <AppContext.Provider value={{ state, dispatch, fetchAll }}>
      {children}
    </AppContext.Provider>
  );
}

export const useApp = () => useContext(AppContext);
