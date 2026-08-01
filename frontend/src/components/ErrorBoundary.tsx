import { Component,type ErrorInfo,type ReactNode } from "react";
import { clearPortfolioCache } from "../storage";
export class ErrorBoundary extends Component<{children:ReactNode;fallback?:ReactNode},{failed:boolean}>{
 state={failed:false};
 static getDerivedStateFromError(){return{failed:true}}
 componentDidCatch(error:Error,info:ErrorInfo){console.error("Portfolio section recovered",error,info.componentStack)}
 render(){if(!this.state.failed)return this.props.children;return this.props.fallback??<main className="recovery" role="alert"><p>Something in this view could not be displayed.</p><button className="button primary" onClick={()=>{clearPortfolioCache();location.assign("/")}}>Reset portfolio cache</button></main>}
}
