import { createStore } from "vuex";
import axios from '../axios';
export default createStore({
    state:{
        isAuthenticated: false,
        token: '',
        isLoading: false,
        user: null,
    },
    getters:{
        getUser(state){
            return state.user
        },
    },
    mutations: {
        initializeApp(state){
            if(localStorage.getItem('isAuthenticated') == 'true'){
                state.token = localStorage.getItem('access')
                state.isAuthenticated = true
            }else{
                state.token = ''
                state.isAuthenticated = false
            };

        },
        setIsLoading(state, status){
            state.isLoading = status
        },
        setToken(state, token){
            state.token = token
            state.isAuthenticated = true
        },
        removeToken(state){
            state.token = ''
            state.isAuthenticated = false
        },
        setUser(state, user) {
            state.user = user;
        },
    },
    actions:{
        async fetchUser({ commit, state }) {
            try {
              const res = await axios.get("/auth/users/me/");
              commit("setUser", res.data);
            } catch (err) {
              console.error("User fetch failed", err);
            }
        },
    },
    modules:{

    }
});